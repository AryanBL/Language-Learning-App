"""Offline regression coverage for blueprint and snapshot identity."""

import shutil
from hashlib import sha256

import pytest
from fastapi import HTTPException
from psycopg.types.json import Jsonb
from test_reading_attempt_logging import Content
from test_reading_reviewer_refinement import RecordingBank

from app.assessment.reading import bank, configuration, diagnostic, skill
from app.assessment.reading.contracts import RUBRIC
from app.assessment.reading.text import ReadingError

EXPECTED_HASHES = {
    "B2": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
    "C1": "cf9206836e0fbe95ba427691f381879446ffe6d854c436c17ece57bc8f8947aa",
}


@pytest.mark.parametrize("level", EXPECTED_HASHES)
def test_latest_blueprint_metadata_and_operation_pins(level):
    config, by_band = configuration.load_current("en", skill_version=skill.SKILL_VERSION)
    contexts = by_band[level]
    assert config.blueprint_hashes == EXPECTED_HASHES
    assert config.blueprint_version == "2.6.0"
    assert sha256((skill.ROOT / "blueprints" / f"{level}.yaml").read_bytes()).hexdigest() == (
        EXPECTED_HASHES[level]
    )
    for context in contexts.values():
        assert context.blueprint.id == context.blueprint.target_band == level
        assert context.blueprint.scoring_unit_bounds.model_dump() == {"min": 8, "max": 10}
        assert context.blueprint.specs[0].words.model_dump() == {
            "min": 600, "max": 950, "target": 750,
        }
        configuration.check_context(config, level, context)
    other = "C1" if level == "B2" else "B2"
    with pytest.raises(ReadingError, match="incompatible_configuration"):
        configuration.check_context(config, other, contexts["generate"])


@pytest.fixture
def blueprint_assets(tmp_path, monkeypatch):
    root = tmp_path / "reading-diagnostic"
    shutil.copytree(skill.ROOT, root)
    monkeypatch.setattr(skill, "ROOT", root)
    return root / "blueprints"


@pytest.mark.parametrize(
    ("change", "code"),
    [("stale", "unexpected_blueprint_hash"), ("missing", "missing_file"),
     ("swapped", "unexpected_blueprint_hash"), ("allocation", "unexpected_blueprint_hash")],
)
def test_stale_blueprint_sources_fail_without_fallback(blueprint_assets, change, code):
    b2 = blueprint_assets / "B2.yaml"
    stale = b2.read_text().replace("max: 950", "max: 900")
    # A second directory must not act as a fallback after the canonical file fails.
    other = blueprint_assets.parent / "versions" / "2.6.0" / "blueprints"
    other.mkdir()
    shutil.copyfile(b2, other / b2.name)
    if change == "missing":
        b2.unlink()
    elif change == "swapped":
        shutil.copyfile(blueprint_assets / "C1.yaml", b2)
    elif change == "allocation":
        b2.write_text(b2.read_text().replace(
            "min_distinct_families: 2", "min_distinct_families: 3",
        ))
    else:
        b2.write_text(stale)
    with pytest.raises(ReadingError, match=code):
        configuration.current_config("en", skill_version=skill.SKILL_VERSION)
    with pytest.raises(HTTPException) as exc:
        configuration.snapshot_for_start(RUBRIC, "en")
    assert exc.value.status_code == 503


@pytest.mark.parametrize("change", ["hash", "definition", "manifest", "stage-pin"])
def test_same_version_stale_database_snapshot_is_rejected(change):
    config = configuration.current_config("en", skill_version=skill.SKILL_VERSION)
    snapshot = config.model_dump(mode="json")
    if change == "hash":
        snapshot["blueprint_hashes"]["B2"] = "0" * 64
    elif change == "definition":
        snapshot["blueprints"]["B2"]["definition"]["passage_specs"][0]["words"]["max"] = 750
    elif change == "manifest":
        snapshot["source_manifest"]["blueprints/B2.yaml"] = "0" * 64
    else:
        snapshot["blueprints"]["B2"]["source_hashes"]["review"] = "0" * 64
    with pytest.raises(HTTPException) as exc:
        configuration.resolve(snapshot, "en", RUBRIC, expected=config)
    assert exc.value.status_code == 409
    content = Content()
    with pytest.raises(HTTPException):
        bank.generate(RecordingBank(), "en", "B2", content, snapshot=Jsonb(snapshot), fixture=True)
    assert content.calls == []


@pytest.mark.parametrize("level", EXPECTED_HASHES)
def test_campaign_trace_and_single_session_pin_same_blueprint(level):
    trace = diagnostic.new_trace(bank.get_settings(), level)
    store, content = RecordingBank(), Content()
    result = bank.generate(store, "en", level, content, fixture=True)
    assert result.module_id, result.reasons
    provenance = store.rows[result.module_id]["provenance"]
    assert provenance["review_input"]["config"] == trace["snapshot"]
    assert provenance["blueprint_hash"] == EXPECTED_HASHES[level]
    assert all(call["blueprint_hash"] == provenance["blueprint_hash"]
               for call in provenance["calls"])


def test_running_generation_keeps_original_pin_until_complete(blueprint_assets):
    class SourceChangesAfterPassage(Content):
        def complete(self, schema, operation, data, system):
            result = super().complete(schema, operation, data, system)
            assert data["blueprint_hash"] == EXPECTED_HASHES["B2"]
            if data.get("segment") == "passage":
                path = blueprint_assets / "B2.yaml"
                path.write_text(path.read_text().replace("max: 950", "max: 900"))
            return result

    store = RecordingBank()
    result = bank.generate(store, "en", "B2", SourceChangesAfterPassage(), fixture=True)
    assert result.module_id, result.reasons
    with pytest.raises(ReadingError, match="unexpected_blueprint_hash"):
        bank.generate(store, "en", "B2", Content(), fixture=True)

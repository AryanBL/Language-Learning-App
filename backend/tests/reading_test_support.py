from uuid import uuid4


def make_profile(client, language="en"):
    assert language == "en"
    return client.post(
        "/api/profiles",
        json={
            "learning_language": "en",
            "support_language": "en",
        },
    ).json()["id"]

def start(client, profile):
    result = client.post(
        f"/api/profiles/{profile}/attempts",
        json={
            "skill": "reading",
            "request_id": str(uuid4()),
        },
    )
    assert result.status_code == 200, result.text
    return result.json()["id"]


def answers(*modules):
    return {
        f"{i}_{k['unit_id']}": k["answer"][0] if isinstance(k["answer"], list) else k["answer"]
        for i, m in enumerate(modules, 1)
        for k in m["frozen_keys"]
    }

def investigation_fixture(*_, **__):
    from app.assessment.reading import bank, reviewer_benchmark

    ctx, allocations, slots, raw = reviewer_benchmark._source()
    draft = bank.scoped.GenerationResponse.model_validate(raw)
    assembly = reviewer_benchmark._assemble(raw, ctx, allocations, slots)
    return ctx, allocations, slots, assembly.candidate, draft


def complete_weighted_reading(client, attempt, monkeypatch):
    from app.assessment.reading import inventory, policy_v6
    from app.config import get_settings
    from app.db import get_pool

    for role in ("GENERATION", "REVIEW", "REFINEMENT"):
        monkeypatch.setenv(f"READING_{role}_PROVIDER", "fixture")
        monkeypatch.setenv(f"READING_{role}_MODEL", "synthetic-v1")
    get_settings.cache_clear()
    path = f"/api/attempts/{attempt}/reading/v4/phases"
    with get_pool().connection() as db:
        snapshot = inventory._snapshot("en")
        modules = []
        for band in (policy_v6.DEFAULT_BLUEPRINT,):
            result = inventory.generate_band(db, "en", band, 3, snapshot, False)
            assert result["module_id"], result
            modules.append(db.execute(
                "SELECT frozen_keys FROM reading_modules WHERE id=%s", (result["module_id"],)
            ).fetchone())
    view = client.post(path, json={"stage": 1}).json()["reading"]
    assert view["state"] == "ready_to_start"
    body = {"delivery_id": view["delivery_id"], "confirmed": True}
    assert client.post(path + "/1/start", json=body).status_code == 200
    draft = {"delivery_id": body["delivery_id"], "request_id": str(uuid4()),
             "base_revision": 0, "changes": answers(*modules)}
    assert client.patch(path + "/1/draft", json=draft).status_code == 200
    return client.post(path + "/1/submit", json={**body, "expected_revision": 1})

# Writing Diagnostic Skill

This application resource bundle defines an English and French CEFR-oriented writing diagnostic for future integration. The [entrypoint](SKILL.md) and [operation manifest](manifest.yaml) describe the minimum inputs for each operation. The [runtime handoff](references/runtime.md) defines ownership, snapshots, workflow and migration needs. Consult the [source register](references/foundations.md) for framework alignment and app-specific design choices.

## Offline validation

From this directory, run `python3 -m unittest discover -s tests -v` in a Python environment with PyYAML and jsonschema (Draft 2020-12). These are offline authoring tools. Sample payloads live in [fixtures](fixtures) and are synthetic. The [matrix](fixtures/matrix.yaml) specifies expected checks for static validation and future blind AI/human evaluation. No model credentials are required. Follow the [calibration plan](references/calibration.md) for empirical validation before consequential use.

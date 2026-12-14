# Docs

Reference material for Remapster contributors. Nothing here is loaded by the addon.

| file | what it is for |
|---|---|
| [`icons/coverage.md`](icons/coverage.md) | Sweep of every marker icon: category, usage counts, what the retail DATs and LandSandBoat hold, mismatches, gaps and rule hit counts. Read this first. |
| [`icons/entity-rules.yaml`](icons/entity-rules.yaml) | Machine-readable rules, one entry per icon key: how to find the entities behind an icon and where their positions come from. The schema is in the file's header comment. Input for the future gatherer scripts. |
| [`icons/inventory.py`](icons/inventory.py) | Regenerates the Remapster side of the sweep (icons, images, metadata, usage per zone) as JSON. Run from the repo root: `python3 -I docs/icons/inventory.py`. |

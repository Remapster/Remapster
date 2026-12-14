# Docs

Reference material for Remapster contributors. Nothing here is loaded by the addon.

| file | what it is for |
|---|---|
| [`icons/coverage.md`](icons/coverage.md) | Sweep of every marker icon: category, usage counts, what the retail DATs and LandSandBoat hold, mismatches, gaps and rule hit counts. Read this first. |
| [`icons/entity-rules.yaml`](icons/entity-rules.yaml) | Machine-readable rules, one entry per icon key: how to find the entities behind an icon and where their positions come from. The schema is in the file's header comment. Input for the future gatherer scripts. |
| [`icons/inventory.py`](icons/inventory.py) | Regenerates the Remapster side of the sweep (icons, images, metadata, usage per zone) as JSON. Run from the repo root: `python3 -I docs/icons/inventory.py`. |
| [`ornaments/survey.md`](ornaments/survey.md) | Catalogue of the ornaments on the hand-drawn maps (banner, compass, exit labels, callouts, notes...): counts, examples, and whether a generator can make each one from game data. Ends with the owner's decisions (file layout, data sources, exit labels replacing the zone icon) and the open questions for the owner and the artist. |
| [`ornaments/format.md`](ornaments/format.md) | JSON format for labels and ornaments on generated maps, one file per map under `metadata/ornaments/`: generated, manual and override sections, world anchors, themes and string keys. |
| [`ornaments/ornament.schema.json`](ornaments/ornament.schema.json) | JSON Schema for ornament map files and theme files. |
| [`ornaments/ornament-rules.yaml`](ornaments/ornament-rules.yaml) | Generator rules, one per ornament type: data sources in priority order (own client data and live captures first, then the LandSandBoat/GordianXI fallbacks), which fallback each rule needs today and what would remove it, placement, what the runtime already draws. Same style as `icons/entity-rules.yaml`. |
| [`ornaments/examples/`](ornaments/examples/) | `151_1.json` (Castle Oztroja map 1 in the format), default and shadowreign themes, and cropped examples of each ornament type. |
| [`ornaments/scan_art.py`](ornaments/scan_art.py) | Scans every hand-drawn map with OCR and template matching (labels, ink colour, compass, banner, edges). Needs tesseract. `python3 -I docs/ornaments/scan_art.py <Windower>/res/zones.lua > scan.json` |
| [`ornaments/validate.py`](ornaments/validate.py), [`ornaments/make_examples.py`](ornaments/make_examples.py) | Validate ornament files (`uv run --with jsonschema python3 -I docs/ornaments/validate.py <files>`); regenerate the example crops. |

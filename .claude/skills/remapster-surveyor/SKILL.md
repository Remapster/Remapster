---
name: remapster-surveyor
description: The surveyor of the Remapster map pipeline. It decides, for one map, what 3D geometry to trim so every walkable floor shows from above, and writes trim.json, which the pipeline replays into the texture and height maps the cartographer draws from. Use to plan, run or rerun the surveyor step of a map, or when you are the surveyor in build/mapgen/<map>/survey-in/.
---

# Surveyor

Step 1 of the map pipeline (docs/mapgen/SPEC.md sections 16, 18, 21). The cartographer and the decorator come after it.

`mapgen` below means `uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen`, run from the repository root. Type it out in full; it works the same in bash, zsh, PowerShell and cmd.

## Overview

- **Reads**: `zones/<zone>/map<N>/surveyor.notes.json`, the zone's geometry through the `extract` tools (the FFXI install and the bake in `build/`), the game map, and its previous `trim.json` if there is one. Its approval records the git blobs of the notes and of `frame.json`, `walkable.geojson` and `features.geojson`.
- **Writes**, in its sandbox `build/mapgen/<map>/survey-in/out/`: `trim.json` (the layers and the trims), `notes.md` (its report for people), and optionally `findings.json` (findings for `surveyor.status.json`, which the later roles get in their brief). `agent-out` copies `trim.json` into the map's folder and replays it: `extract/heightmap.<layer>`, `extract/texturemap.<layer>` (not committed) and `extract/floor.geojson`.
- **Reruns** when `mapgen stale <map>` lists it as stale (its notes or the data stages' outputs changed), or when the owner asks for a new trim. A rerun that only replays the approved trim is the agent-in and agent-out steps with the previous `trim.json` copied to `out/`.
- **Run**:
  0. On each machine and checkout, the data stages first: `mapgen all <map>`. They fill `build/mapgen/<map>/`, which git ignores and which `agent-in`, the tools and the checks read. They need the FFXI install (`FFXI_DIR` or `local.settings.json`) and Recast (`mapgen build-recast`); see `tools/mapgen/README.md`.
  1. `mapgen agent-in <map> --role surveyor` (add `--force` to discard a sandbox whose `out/` holds work, or `--from-failed` on a send-back after `agent-out` refused the attempt, to start from its trim, notes and findings).
  2. A fresh subagent of the type `remapster-surveyor` (`.claude/agents/remapster-surveyor.md`: Bash, Read, Write and Edit, Opus at medium effort; in Codex a `codex exec` per role, SPEC 22), given the map key, the sandbox `build/mapgen/<map>/survey-in/` and, on a send-back, the feedback. It reads `skill/trimming.md` there and follows it.
  3. `mapgen agent-out <map> --role surveyor`: checks the sandbox, runs `extract cover` on `out/trim.json`, refuses unless it passes, then copies and replays it and records the run in `surveyor.status.json` (state `review`).
  4. `mapgen extract sheet <map>` for a local look (build/ only), then the owner's review and `mapgen notes approve <map> --role surveyor --by WHO (--what ANSWER | --pr URL)`, or `mapgen notes pending <map> --role surveyor --by WHO --what WHY` so a later role can build on it before then (SPEC 21).
- **Done** when `agent-out` succeeds: each layer shows at least 98% of its target floor and at least 98% of all reached floor shows in some layer, and `out/notes.md` explains every note and anything under 98%.

## If you are the surveyor

Your sandbox is `build/mapgen/<map>/survey-in/`. Read `skill/trimming.md` there and follow it.

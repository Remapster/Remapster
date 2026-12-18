---
name: remapster-surveyor
description: The surveyor of the Remapster map pipeline. It decides, for one map, what 3D geometry to trim so every walkable floor shows from above, and writes trim.json, which the pipeline replays into the texture and height maps the cartographer draws from. Use to plan, run or rerun the surveyor step of a map, or when you are the surveyor in <work root>/runs/<zone>/map<N>/survey-in/.
---

# Surveyor

Step 1 of the map pipeline (docs/mapgen/SPEC.md sections 16, 18, 21). The cartographer and the decorator come after it.

`mapgen` below means `<repo>/mg`, the wrapper at the repository root (`mg.cmd` on Windows; `<repo>/mgpy` is Python with every package the pipeline uses). It works from any folder, so never `cd` first; give paths in full.

## Overview

- **Reads**: `zones/<zone>/map<N>/surveyor.notes.json`, the zone's geometry through the `extract` tools (the FFXI install and the bake in the work root's cache), the game map, and its previous `trim.json` if there is one. Its approval records the git blobs of the notes and of `frame.json`, `walkable.geojson` and `features.geojson`.
- **Writes**, in its sandbox `<work root>/runs/<zone>/map<N>/survey-in/out/`: `trim.json` (the layers and the trims), `notes.md` (its report for people), and optionally `findings.json` (findings for `surveyor.status.json`, which the later roles get in their brief). `agent-out` copies `trim.json` into the map's folder and replays it into the map's cache folder, `<work root>/cache/<zone>/map<N>/extract/` (not committed): `heightmap.<layer>`, `texturemap.<layer>`, `floor.geojson` and `water.webp`.
- **Reruns** when `mapgen next <map>` names it: in a run, or in a review loop after the reviewer sent it `fix` notes (SPEC 27); and when `mapgen stale <map>` lists it as stale (its notes or the data stages' outputs changed), or when the owner asks for a new trim. A rerun that only replays the approved trim is the agent-in and agent-out steps with the previous `trim.json` copied to `out/`.
- **Run**:
  0. On each machine and checkout, the data stages first: `mapgen all <map>`. They fill the map's folders in the work root (`mapgen workdir` prints the work root: `workDir` in `local.settings.json`, default `build/` in the repository): `cache/<zone>/map<N>/`, rebuilt from the DATs, and the run folder `runs/<zone>/map<N>/`, which `agent-in`, the tools and the checks read. They need the FFXI install (`FFXI_DIR` or `local.settings.json`) and Recast (`mapgen build-recast`); see `tools/mapgen/README.md`.
  1. `mapgen agent-in <map> --role surveyor` (add `--force` to discard a sandbox whose `out/` holds work, or `--from-failed` on a rerun after `agent-out` recorded a failure, to start from its trim, notes and findings).
  2. A fresh subagent of the type `remapster-surveyor` (`.claude/agents/remapster-surveyor.md`: Bash, Read, Write and Edit, Opus at medium effort; in Codex a `codex exec` per role, SPEC 22), given the map key, the sandbox `<work root>/runs/<zone>/map<N>/survey-in/` and, on a send-back, the feedback. It reads `skill/trimming.md` there and follows it.
  3. `mapgen agent-out <map> --role surveyor`: checks the sandbox, runs `extract cover` on `out/trim.json`, if it passes copies and replays it and records the run in `surveyor.status.json` (state `review`). With errors it copies nothing and records the failure; the coordinator then reruns the role (`agent-in --from-failed`) or accepts the attempt as it is (`mapgen accept <map> <stage> --by WHO --why '...'`), as `mapgen next` offers, at most 3 extra runs per review loop (SPEC 22.7).
  4. `mapgen extract sheet <map>` for a local look (in the run's `review/extract/`, never committed), then the owner's review and `mapgen notes approve <map> --role surveyor --by WHO (--what ANSWER | --pr URL)`, or `mapgen notes pending <map> --role surveyor --by WHO --what WHY` so a later role can build on it before then (SPEC 21).
- **Drive**: in a run, steps 1 and 3 are one command, `<repo>/mg advance <map>` (SPEC 28). It ends the agent in flight (its wall time from `agent-in` to `agent-out` into the run's `log.txt`, `agent-out`, the pending note, a commit of the stage's files as the owner: `ownerName` and `ownerEmail` in `local.settings.json`, else git's `user.name` and `user.email`), runs the data steps up to the next agent (`compose`, `check`), runs its `agent-in` and prints the exact prompt for step 2. It stops and shows the choices of `mapgen next` when a stage failed (SPEC 22.7; `--rerun` reruns it) and when a review loop ends.
- **Pictures**: `ximap` (`<repo>/xi`, or `xi.cmd` on Windows, from any folder) crops any part of the map from the run's newest files, the work root, then `zones/` (`--from zones` for the committed ones only), and says which file each picture comes from and whether it is out of date: `ximap crop <zone> <map> H-8 I-9 --zoom 2 --maps texture:all,height:all,texture:merged`. `ximap types <zone> <map>` lists the types (SPEC 26). The pictures hold the game's data and stay in the run folder's `views/`.
- **SVGs**: `svgq` (`<repo>/mgpy tools/mapgen/agent/svgq.py`, also in every sandbox) lists, shows and edits the map's SVGs by element, in px: `svgq list -f zones/<zone>/map<N>/drawing.svg --box x0 y0 x1 y1`; `svgq --help` (SPEC 28).
- **Files**: keep everything short and mid-term of the run (attempt notes, reports, logs, helper scripts) in the run folder `<work root>/runs/<zone>/map<N>/`, and sheets and reports before the PR picks them in its `review/`; nothing in the repository. Only `mapgen sheets <map>` writes into git (`docs/mapgen/sheets/`). Once the map's PR merges, `mapgen all` archives the run.
- **Done** when `agent-out` succeeds (or the coordinator accepts the attempt): each layer shows at least 98% of its target floor and at least 98% of all reached floor shows in some layer, and `out/notes.md` explains every note and anything under 98%.

## If you are the surveyor

Your sandbox is `<work root>/runs/<zone>/map<N>/survey-in/`. Read `skill/trimming.md` there and follow it.

---
name: remapster-decorator
description: The decorator of the Remapster map pipeline. On top of the owner-approved floorplan it draws the landmarks, the stairs, the doors, the decorations that explain floor nobody walks outside rooms, optional decor in rooms, one-way lines, and the labels with their leader lines, as decor.svg and labels.json, checked by decorcheck. Use to plan, run or rerun the decorator step of a map, or when you are the decorator in <work root>/runs/<zone>/map<N>/decor-in/.
---

# Decorator

Step 5 of the map pipeline (docs/mapgen/SPEC.md sections 19 to 23). It comes after the cartographer and is the last role.

`mapgen` below means `uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen`, run from the repository root. Type it out in full; it works the same in bash, zsh, PowerShell and cmd.

## Overview

- **Reads**, all placed in its sandbox `<work root>/runs/<zone>/map<N>/decor-in/` by `agent-in`: `decorator.notes.json`, the approved `drawing.svg` (read-only), `unwalked.json` (the floor nobody walks), `water.webp` (the water seen from above), the brief (with the surveyor's and the cartographer's findings), the layer texture and height maps, the game map, `features.geojson`, `frame.json`, the exits, the style and the gallery, and the `decor.svg` and `labels.json` to start from: its previous ones, or the files `agent-in` prepares (the 2048 px canvas with the drawing's areas as empty groups; no labels). Everything in the sandbox is in px of the 2048 px map (SPEC 25). Its approval records the git blobs of the notes, `drawing.svg`, the data stages' outputs and the surveyor's.
- **Writes**, in `decor-in/out/`: `decor.svg` (area groups; each element on the layer `water`, `landmarks`, `decorations`, `stairs` or `doors`), `labels.json`, `notes.md` (its report, with a `## Stairs` section), and `findings.json` (one finding per stair candidate, and anything the owner should decide). `agent-out` copies `decor.svg` and `labels.json` to `zones/<zone>/map<N>/`.
- **Reruns** when `mapgen next <map>` names it: in a run, or in a review loop after the reviewer sent it `fix` notes (SPEC 27); and when `mapgen stale <map>` lists it as stale (its notes changed, or the drawing, or an earlier role is stale), or when the owner asks for a new pass. A rerun starts from the previous decor and labels and the notes.
- **Run**:
  0. On each machine and checkout, the data stages first: `mapgen all <map>`. They fill the map's folders in the work root (`mapgen workdir` prints the work root: `workDir` in `local.settings.json`, default `build/` in the repository): `cache/<zone>/map<N>/`, rebuilt from the DATs, and the run folder `runs/<zone>/map<N>/`, which `agent-in` and the checks read (see `tools/mapgen/README.md`).
  1. `mapgen agent-in <map> --role decorator` (refuses without `zones/.../drawing.svg`; the drawing must be approved or pending, or `decorcheck` fails; add `--force` to discard a sandbox whose `out/` holds work, or `--from-failed` on a send-back after `agent-out` refused the attempt, to start from its work with fresh rounds).
  2. A fresh subagent of the type `remapster-decorator` (`.claude/agents/remapster-decorator.md`: Bash, Read, Write and Edit, Opus at medium effort; in Codex a `codex exec` per role, SPEC 22), given the map key, the sandbox `<work root>/runs/<zone>/map<N>/decor-in/` and, on a send-back, the feedback. It reads `skill/decorating.md` there and follows it.
  3. `mapgen agent-out <map> --role decorator`: checks the sandbox (its files, the leak grep, at most 3 rounds and 3 previews per round, no script that runs a check around its log), refuses unless the last counted `decorcheck` round passed on `out/` as it is now, runs `decorcheck` uncounted, refuses on any error, then copies the outputs and records the run and its findings in `decorator.status.json` (state `review`).
  4. `mapgen compose <map>`, `mapgen check <map>` and the reviewer's loop (`mapgen next <map>` names each step, SPEC 27), then `mapgen sheets <map>` and the owner's review and `mapgen notes approve <map> --role decorator --by WHO (--what ANSWER | --pr URL)` (SPEC 21).
- **Pictures**: `ximap` (`uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python tools/mapgen/agent/ximap.py`, from the repository root) crops any part of the map from the run's newest files, the work root, then `zones/` (`--from zones` for the committed ones only), and says which file each picture comes from and whether it is out of date: `ximap crop <zone> <map> H-8 I-9 --zoom 2 --maps map,original-decor,texture-decor`. `ximap types <zone> <map>` lists the types (SPEC 26). The pictures hold the game's data and stay in the run folder's `views/`.
- **Files**: keep everything short and mid-term of the run (attempt notes, reports, logs, helper scripts) in the run folder `<work root>/runs/<zone>/map<N>/`, and sheets and reports before the PR picks them in its `review/`; nothing in the repository. Only `mapgen sheets <map>` writes into git (`docs/mapgen/sheets/`). Once the map's PR merges, `mapgen all` archives the run.
- **Done** when `agent-out` succeeds: `decorcheck` has no errors (the floorplan is the approved or pending one, the water lies in the water seen from above and off the floor, every piece of unwalked floor outside rooms and every `draw` note is explained, labels cite their source and end on floor, every flight sits on a rise), the sandbox is clean, and `out/notes.md` answers every note and lists each stair candidate.

## If you are the decorator

Your sandbox is `<work root>/runs/<zone>/map<N>/decor-in/`. Read `skill/decorating.md` there and follow it.

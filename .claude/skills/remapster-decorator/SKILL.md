---
name: remapster-decorator
description: The decorator of the Remapster map pipeline. On top of the owner-approved floorplan it draws the landmarks, the stairs, the decorations that explain floor nobody walks, and the labels with their leader lines, as decor.svg and labels.json, checked by decorcheck. Use to plan, run or rerun the decorator step of a map, or when you are the decorator in build/mapgen/<map>/decor-in/.
---

# Decorator

Step 5 of the map pipeline (docs/mapgen/SPEC.md sections 19, 20, 21). It comes after the cartographer and is the last role.

`mapgen` below means `uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen`, run from the repository root. Type it out in full; it works the same in bash, zsh, PowerShell and cmd.

## Overview

- **Reads**, all placed in its sandbox `build/mapgen/<map>/decor-in/` by `agent-in`: `decorator.notes.json`, the approved `drawing.svg` (read-only), `unwalked.json` (the floor nobody walks), the brief (with the surveyor's and the cartographer's findings), the layer texture and height maps, the game map, `features.geojson`, `frame.json`, the exits, the style and the gallery, and its previous `decor.svg` and `labels.json`. Its approval records the git blobs of the notes, `drawing.svg`, the data stages' outputs and the surveyor's.
- **Writes**, in `decor-in/out/`: `decor.svg` (groups `landmarks`, `decorations`, `stairs`), `labels.json`, `notes.md` (its report, with a `## Stairs` section), and `findings.json` (one finding per stair candidate, and anything the owner should decide). `agent-out` copies `decor.svg` and `labels.json` to `zones/<zone>/map<N>/`.
- **Reruns** when `mapgen stale <map>` lists it as stale (its notes changed, or the drawing, or an earlier role is stale), or when the owner asks for a new pass. A rerun starts from the previous decor and labels and the notes.
- **Run**:
  0. On each machine and checkout, the data stages first: `mapgen all <map>`. They fill `build/mapgen/<map>/`, which git ignores and which `agent-in` and the checks read (see `tools/mapgen/README.md`).
  1. `mapgen agent-in <map> --role decorator` (refuses without `zones/.../drawing.svg`; the drawing must be approved or pending, or `decorcheck` fails; add `--force` to discard a sandbox whose `out/` holds work).
  2. A fresh subagent, loaded with this skill, works in `build/mapgen/<map>/decor-in/` and follows `skill/decorating.md` there.
  3. `mapgen agent-out <map> --role decorator`: checks the sandbox (its files, the leak grep, at most 3 rounds and 3 previews per round, no tracing scripts), refuses unless the last counted `decorcheck` round passed on `out/` as it is now, runs `decorcheck` uncounted, refuses on any error, then copies the outputs and records the run and its findings in `decorator.status.json` (state `review`).
  4. `mapgen compose <map>` and `mapgen sheets <map>`, then the owner's review and `mapgen notes approve <map> --role decorator --by WHO (--what ANSWER | --pr URL)` (SPEC 21).
- **Done** when `agent-out` succeeds: `decorcheck` has no errors (the floorplan is the approved or pending one, every piece of unwalked floor and every `draw` note is explained, labels cite their source and end on floor, every flight sits on a rise), the sandbox is clean, and `out/notes.md` answers every note and lists each stair candidate.

## If you are the decorator

Your sandbox is `build/mapgen/<map>/decor-in/`. Read `skill/decorating.md` there and follow it.

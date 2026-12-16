# Lower Jeuno (245), decorator pass 1

Step 5 of the pipeline ([SPEC](../SPEC.md) section 19), 2026-12-15. The owner approved cartographer pass 2 ("looks right"). The decorator now has instructions, its own sandbox and its own check. A fresh decorator agent then drew the landmarks, the decorations and the labels of 245 on top of the approved floorplan. This report is for the owner's eye check.

**Verdict.** `decorcheck` passes in 3 rounds: 0 errors and 0 warnings. All 32 pieces of floor nobody walks are explained, 26 by a decoration and 6 by an exit label. Both of the owner's notes are drawn: the counter across Gems by Kshama and the fountain over its basin. There are 10 labels taken from the game map, and each shop leader ends inside its own shop room. The composition follows the game map: a shop column on the right, the Chamber and auction house on the left, the gold Chamber block, the fountain, and the tower ring with the residential arcs. The floorplan is unchanged; `check` confirms the drawing is the approved blob.

Two weak spots for the eye check. The arcs are thin separate curves, where the game map draws a heavy arc band with crossbars. The shop rooms around Kshama are cluttered with small furniture shapes (see "Ranked problems").

The composed `map.svg` is not committed.

## What changed (commits 450f8f9 and this one)

| owner decision or design point | change | where |
|---|---|---|
| the decorator's instructions | `agent/DECORATOR.md`, in the cartographer's style: rules, files, viewer, what to draw, order (landmarks, decorations, labels), checks, limits | `tools/mapgen/agent/` |
| draw on top, never change the floorplan | the decorator writes `decor.svg` (groups `landmarks`, `decorations`) and `labels.json`. `compose` places them in `buildings.gen.landmarks` and `decorations.gen.decor`, above the cartographer's | `compose.py` |
| its sandbox | `agent-in --role decorator` builds `build/mapgen/<map>/decor-in/`: the cartographer's files with `DECORATOR.md` and `decorator.notes.json` instead, plus the approved `drawing.svg` (read-only) and `unwalked.json` (the floor nobody walks: reason, box, room and drawn share, but no outlines). A piece past an exit within 3 yalm of its exit box is explained by that exit's label | `sandbox.py`, `decorcheck.unwalked_doc` |
| a check for the decorator | `decorcheck`. Errors: *floorplan* (the drawing must be the blob the owner approved); *structure* (no floor, wall or step class and no id of the drawing's in decor.svg); *explained* (every piece of floor nobody walks and every `draw` note is named in a nearby element's `data-explains`); *labels* (sources cited as `gamemap:`, `brief:` and so on, leaders end on floor, a label in a room names it in `room` and sits in that room as drawn); *leak* (the outputs, the notes and the sandbox's inputs). `check` reports it as the row "decorator" | `decorcheck.py`, `criteria.py`, `check.py` |
| cap the free preview check | `compose --preview` runs at most 3 times per round for both roles, logged in `preview.log` and refused past the limit. `verify` fails on more than 3 previews before a round, on an unlogged `preview/map.png`, and on a scratch script that imports `tools.mapgen` (the way to run a check without its log). The limit is `sandbox.PREVIEWS`; the owner may change it | `sandbox.py`, `cli.py`, `CARTOGRAPHER.md` |
| the owner's approval | `cartographer.status.json`: approved by Akaden, 2026-12-15, at commit da6f0ff, with the drawing's blob. The drawing is now committed. `notes 245` reports the approval as stale if the drawing changes | `zones/245/map1/` |
| review spots | `decorator.notes.json` gains four `review` notes for the sheet: chamber, shop-labels, exits-north, exits-south | `zones/245/map1/` |
| view.py | `--over decor` lays `out/decor.svg` on a view; `--over drawing` falls back to the approved `drawing.svg` | `agent/view.py` |

**A decorcheck bug the agent found.** The drawing has an empty `<g id="decorations"/>`, and decor.svg needs a group with the same id. The id-reuse rule counted that as a clash, so no decor.svg could pass. The agent reported it rather than work around it, and left round 3 unused. The rule now compares only the drawing's element ids, not its top-level group names. A test covers it. I asked the agent to spend its third round on the fixed check, and it passed with the files unchanged.

**Tests.** 287 pass, and pyflakes is clean. The 13 new tests (`test_decorcheck.py`) cover: the sandbox's inputs, and that it refuses to build without a drawing; a good decor passing; unexplained pieces and notes; a decoration named but too far away; floorplan classes, ids and groups; a changed or missing approval; the label rules, including a leak in a note; the round limit and agent-out; compose placing the decor on top; the decorator's preview; the preview cap per round; verify reading the preview log; and scripts that import the checks.

## How the agent worked

A fresh Claude Code subagent (Opus, high effort) was given only `build/mapgen/245/decor-in/`. It made 134 tool calls over about 24 minutes.

| round | previews before it | decorcheck |
|---|---|---|
| 1 | 3 (one wasted, only to reread the error list) | 1 error: the id bug above |
| 2 | 2 | 1 error: the same |
| 3 | 0 | **pass**: 0 errors, 0 warnings, files unchanged |

Its scripts (`build/mapgen/245/decor1/agent-notes.md`): `build.py`, which writes the SVG and JSON from coordinates it chose, and clips its shapes to the drawn floor with shapely; `fitcircle.py`, a least-squares circle fit to points it read off the views (the tower ring, the arc band edges); `selfcheck.py`, which measures its own elements against the piece boxes. `verify` finds no tracing call and no import of the pipeline.

**What it was unsure of** (also in `decorator.status.json` findings):
- **Othon's Garments and Waag-Deeg's Magic Shop.** The game map joins them with one bracketed leader, so it doesn't say which shop is on which floor. It guessed Othon's upstairs (458) and Waag-Deeg's downstairs (461).
- **The auction house and the Chamber.** It took room 464 as the Lower Auction House, because of its two booths and the game map's leader into it. The rest of the gold block is the Chamber of Commerce and Industry. That block is not floor, so its leader ends on the square at the block's corner.
- **Holy Owen's Square and Market Bridge.** It placed them as the game map prints them: the square's name outside the square with a leader, and Market Bridge beside the street.
- **What some pieces are.** Two raised pieces under walkway P9 are drawn as a hatched slope, and curved pieces in rooms 460 and 463 as half-round counters. The two "past an exit" pieces with no exit nearby are drawn as a kerbed bed and crates.

## Criteria (SPEC 13, `check`)

| # | criterion | decor 1 | pass |
|---|---|---|---|
| L1 | walls on the art's walls | unchanged from pass 2: 0.632 within 4 px at (12, 3) | miss, as before |
| L2 to L8 | the floorplan | unchanged from pass 2 | as before (L7 misses) |
| L9 | height reads | 10 of 18 walls in order (pass 2: 12 of 18). The drawing is the same; L9 samples brightness on map.png, and the decor and leaders now lie on some of the sampled strips | miss |
| L11 | the agent never saw the art | `check` reads the cartographer's sandbox, `agent-in`: its `preview/map.png` has no `preview.log`, because pass 2 ran before the cap existed. The decorator's sandbox is clean | miss, by the new rule |
| L12 | simpler than attempt 1 | unchanged | miss, only because L1 misses |
| decorator | SPEC 19 | 39 decor elements, 10 labels, 32/32 pieces explained; decorcheck and its sandbox clean | **pass** |
| L13 | human review | the sheet below | owner |

## Review sheet

The images hold Square Enix-derived renders and Spalose's art. They stay in `build/` and are not committed. Each image sets decor 1 beside pass 2 (no labels), Spalose's art (at its measured offset) and the game map. The close-ups also show the `ground` and `upper` texture maps first.

| image | what |
|---|---|
| `build/mapgen/245/decor1/full.png`, `street.png` | the finished map, side by side |
| `build/mapgen/245/decor1/spot-fountain.png` | the fountain over the basin, with its rim, the hedge and the kerbed bed |
| `build/mapgen/245/decor1/spot-kshama.png` | the counter across Gems by Kshama, the display table, the half-round counter of 460 |
| `build/mapgen/245/decor1/spot-chamber.png` | the gold Chamber block, the Lower Auction House (464) with its booths, and their labels |
| `build/mapgen/245/decor1/spot-arcs.png` | the tower ring and the Residential Area arcs |
| `build/mapgen/245/decor1/spot-shop-labels.png`, `spot-shops.png` | the shop column and its leaders into the rooms |
| `build/mapgen/245/decor1/spot-exits-north.png`, `spot-exits-south.png` | the exit labels with the ring, the arcs and the stairways; the Rolanberry gate and the stables |
| `build/mapgen/245/decor1/spot-tenshodo.png`, `spot-stables.png`, `spot-stairs.png` | the other review spots |
| `build/mapgen/245/decor1/agent-notes.md`, `decorcheck.md` | the agent's notes, and its last decorcheck with every piece and what explains it |
| `zones/245/map1/map.svg`, `map.png` | decor 1 (not committed) |
| `build/mapgen/245/decor-in/` | the sandbox as the agent left it, with `decorcheck.log` and `preview.log` |

## Ranked problems

1. **The arcs.** The game map draws the Residential Area arcs as a strong band with crossbars that meet the tower ring. Decor 1 draws three thin curves cut wherever they cross floor, so the north end reads weaker than the game map's. A decorator note could ask for the band as two concentric arcs with their crossbars.
2. **Clutter in the shops.** The display table, the half-round counters and the booths sit inside stacked room outlines (459 over 460), and at full size they read as noise. The game map shows no furniture. A rule could be: one counter line per shop, and no furniture unless it is the only thing explaining a piece.
3. **Othon's and Waag-Deeg's floors, and auction house against Chamber.** These need the owner's knowledge of the game (findings `othon-waag-deeg`, `auction-vs-chamber`).
4. **L11 on the cartographer's old sandbox.** It fails under the new preview rule because pass 2 ran before the log existed. Rebuilding `agent-in` clears it, but also discards the pass-2 sandbox. I left it as evidence.
5. **L9 now samples over the decor.** L9 should mask out the decor and the leaders the way it masks walls and treads.

## How to reproduce

From the repo root, with `R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)`:

```
"${R[@]}" notes 245 && "${R[@]}" brief 245 && "${R[@]}" agent-in 245 --role decorator --force
# a fresh agent follows build/mapgen/245/decor-in/DECORATOR.md (Claude Code subagent, reads only decor-in)
"${R[@]}" agent-out 245 --role decorator && "${R[@]}" compose 245 && "${R[@]}" check 245
"${R[@]}" drawsheet 245 decor1 --against build/mapgen/245/draw2/map.png
```

**Pass 2.** The owner corrected the auction house at the eye check: it is the narrow room east of the street, and the gold block is only the Chamber. See [245-decor-2.md](245-decor-2.md).

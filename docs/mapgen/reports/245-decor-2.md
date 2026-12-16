# Lower Jeuno (245), decorator pass 2: the Lower Auction House

A correction to [decor pass 1](245-decor-1.md), 2026-12-15. At the eye check the owner said: "The lower auction-house is actually on the other side of the street. The gold-roof building is the chamber of commerce and industry and the 'Lower Auction House' label is pointing there instead." His screenshot marked the narrow room on the east side of the main street, opposite the gold Chamber block and just south of the fountain. Pass 1 had guessed the other way (finding `auction-vs-chamber`).

**Verdict.** The Lower Auction House leader now crosses the street and ends in that east room, and the gold block carries only the Chamber of Commerce and Industry label. `decorcheck` passed in 1 round with 0 errors and 0 warnings. The floorplan is unchanged, and `check` passes. Everything else is as in pass 1.

## How it was fixed

The fix went through the pipeline, not by hand:

1. The owner's correction is the note `lower-auction-house` in `decorator.notes.json` (by Akaden (owner), why: the eye check of decor pass 1). It also answers `auction-vs-chamber` as a decision in `decorator.status.json`.
2. `agent-in 245 --role decorator --force` rebuilt the sandbox with the new note and pass 1's `decor.svg` and `labels.json`. The pass-1 sandbox is kept in `build/mapgen/245/decor1/decor-in-pass1/`.
3. A fresh decorator agent (Opus, high effort, given only `decor-in/`) started from pass 1 and changed only what the note asks for. It used 23 tool calls in about 3 minutes, 1 decorcheck round and 1 preview. Its script is `scratch/pass2.py`.
4. `agent-out`, `compose` and `check`.

| element | pass 1 | pass 2 |
|---|---|---|
| label `shop.lower-auction-house` | anchor (262.3, 219.1) inside the gold block, `room` 464 | anchor (281.5, 229.0) on the drawn floor of the east room, no `room` (the room is not a sub-area). The label stays on the west where the game map prints it, 7 units lower, so its level leader passes south of the Chamber block's corner and crosses the street |
| its `note` | `gamemap: ...` | `notes: lower-auction-house; gamemap: ...` |
| `walkway.planter` (explains floor.0.dd22dbc9) | a green planter strip | `counter.auction-house`, a counter bar on the planter's east edge, explaining the same piece: players bid across it from the street |
| `counter.auction-1`, `-2` in room 464 | "auction" booths | `counter.chamber-1`, `-2`, same shapes, explaining the same pieces |

The `building.chamber-of-commerce` label is unchanged and is now the only label in the gold block.

**What the agent was unsure of.** Counter or planter: the ground texture shows gravel and a few shrubs along the strip. The strip nobody walks is about 1 unit wide and 26 long, which reads as a counter line. If the owner prefers the planter, the pass-1 shape can go back without touching the label. The `auctionhouse` marker in the features lies at (296.2, 231.2), past the room's outer wall, so it confirms the east side but couldn't be the anchor. The agent also noticed that the long straight run of `wall.walkway-nw-6` does not show as a heavy wall line in the composed map. That wall is in the cartographer's layer, so it was left alone, and it is noted here for the owner.

## Checks

| check | result |
|---|---|
| `decorcheck 245` | 0 errors, 0 warnings (the agent's round 1; my rerun after `agent-out` gives the same, and counts as round 2 in `decor-in/decorcheck.log`) |
| `check 245` | passed. The row "decorator" passes: 39 decor elements, 10 labels, 32/32 pieces explained, sandbox clean. L1, L7, L9, L11 and L12 miss exactly as in pass 1 (L11 still reads the cartographer's old `agent-in`) |
| tests | 287 pass (`unittest discover -s tools/mapgen/tests`), pyflakes clean |
| `regress` | passes on 151_1, 230, 235, 100 and 245, numbers as before, and it changed no tracked file |
| `notes 245` | notes and status files clean |

## Review sheet

`drawsheet 245 decor2 --against build/mapgen/245/decor1/map.png build/mapgen/245/draw2/map.png`. `decor1/map.png` is pass 1 composed again from its committed files. Each image sets decor 2 beside decor 1, pass 2 of the drawing, Spalose's art and the game map. The images stay in `build/` and are not committed.

| image | what |
|---|---|
| `build/mapgen/245/decor2/full.png`, `street.png` | the whole map and the street |
| `build/mapgen/245/decor2/spot-auction-house.png` | the new close-up (review note `review-auction-house`): the east room with its counter and the leader across the street, the gold Chamber block with its own label |
| `build/mapgen/245/decor2/spot-*.png` | the other review spots, as in pass 1 |
| `build/mapgen/245/decor2/agent-notes.md`, `decorcheck.md` | the agent's notes for pass 2 and its decorcheck |

The composed `map.svg` is not committed.

## How to reproduce

From the repo root, with `R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)`:

```
"${R[@]}" notes 245 && "${R[@]}" brief 245 && "${R[@]}" agent-in 245 --role decorator --force
# a fresh agent follows build/mapgen/245/decor-in/DECORATOR.md, starting from pass 1 and the note lower-auction-house
"${R[@]}" agent-out 245 --role decorator && "${R[@]}" compose 245 && "${R[@]}" check 245
"${R[@]}" drawsheet 245 decor2 --against build/mapgen/245/decor1/map.png build/mapgen/245/draw2/map.png
```

**Approved.** The owner checked decor pass 2 and said it looks right, keeping the auction-house strip as a counter. The approval (by Akaden (owner), 2026-12-15, commit 5bb6a24, with the blobs of `decor.svg` and `labels.json`) and the counter decision are in `decorator.status.json`.

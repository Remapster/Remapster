# Lower Jeuno (245), attempt 2

Build step 7 of [spec v2](../SPEC.md) section 14, 2026-12-15. A fresh Claude Code subagent drew the map. It was given only `build/mapgen/245/agent-in/` and `PROMPT.md`, and it started from a blank canvas. Then `drawcheck`, `agent-out`, `compose` and `check` ran on its drawing. `map.svg`, `drawing.svg` and `labels.json` are in `zones/245/map1/` but not committed; they wait for the owner's review (L13). `compose` also wrote the agent's ten labels into `metadata/ornaments/245.json`. That change is held back too: a copy is in `build/mapgen/245/report2/ornaments-245-with-agent-labels.json`, and the next `compose 245` writes it again.

**Verdict.** This is a cleaner map than attempt 1, but it does not read like Spalose's yet. The contract held. The agent never saw the art, finished in 2 rounds, and its drawing passes every data check (L2 to L8, L11). It cut wall vertices from 267 to 23 per 100 yalm. L1 still misses: 0.26 of the wall length lies within 4 px of the art's walls at zero shift. At the art's offset the share is 0.65, but p90 is 14 px and the beyond-24 px share is 0.07. Those numbers say the walls are in the right place, not that they are drawn the way Spalose draws them. The agent's "freehand" drawing was a script that simplified `walkable.geojson` and squared it to the street axes. The result still follows every notch of the collision mesh that is wider than a yalm. It also leaves out what the art draws: the sunken channel's two long walls, the crossbars as bars, and the Chamber of Commerce as a solid block. The height shading makes things worse. Drop shadows put dark brown blots on the street, and the crossbars do not read lighter than the sunken middle (L9 miss). The fixes are problems 1 to 4.

## Images

The images are Square Enix-derived renders, so they stay in `build/` and are not committed. "How to reproduce" below regenerates them.

| image | what |
|---|---|
| `build/mapgen/245/report2/side-by-side.png` | the street area: attempt 2 composed, attempt 1, Spalose's art, the game map |
| `build/mapgen/245/report2/full.png` | the same four, whole map |
| `build/mapgen/245/report2/zoom-centre.png` | attempt 2, attempt 1 and the art at full resolution around Market Bridge |
| `build/mapgen/245/report2/overlay.png` | `check`'s overlay of the geometry on the art |
| `zones/245/map1/map.svg`, `map.png` | attempt 2 (not committed) |
| `build/mapgen/245/attempt1/245.png`, `245.svg` | attempt 1, kept because the old assembler is gone |
| `build/mapgen/245/agent-in/preview/map.png`, `views/` | what the agent saw |

## How the agent worked

The agent used 60 tool calls over 6.8 minutes and wrote three scripts in `scratch/`. `build.py` takes `walkable.geojson`, rotates it 30° so the street axes are x and y, closes (r 0.6) and opens (r 0.45) it, simplifies with Douglas-Peucker at 0.45, and snaps every edge within 10° of an axis onto that axis. It then cuts gaps at doors and exits, moves level-0 edges under level 1 into `walls-hidden`, spaces treads 2 map units apart, and draws the unreached roads past the exits as `context`. `labels.py` writes the ten labels, which it read off the game map. PROMPT.md allows scratch scripts, and the agent named them in `out/notes.md`.

| round | drawcheck | what changed |
|---|---|---|
| before the first full drawing | 7 errors (doors ×7), 6 warnings (tread count ×5, over-detail at 13% short segments) | gaps cut at every door; tread spacing rule; segments under 0.8 map units merged |
| still before | 14 errors (levels) | the merge pulled level-1 outline walls inside the level-1 floor; merging now runs on level 0 only |
| first full drawing | 0 errors, 0 warnings | labels added; the preview showed a 2 m.u.² floor scrap at (271, 193) |
| round 1 | 0, 0 | minimum piece size 1.5 to 2.5 m.u.², which drops the scrap; `context` added for the bridges and roads past the exits |
| round 2 | 0, 0 | looked again at the Chamber of Commerce, the stair at (255, 253) and the south end; changed nothing and stopped |

**Where drawcheck pushed back:**
- **Doors.** This was a drawcheck bug, not a drawing error. `drawcheck` read a `<use>` stencil's x, y as its placement point. PROMPT.md says x, y is the point minus the anchor. The agent followed the prompt, its 19 door stencils were each counted 3.2 map units off, and so it fell back on wall gaps. Fixed in this step: `use_point` now adds the stencil's anchor and applies the rotate. A test covers it, and the drawing still passes.
- **Over-detail.** The short-segment warning (13 to 16%) made the agent merge short segments, which made its walls simpler.
- **Levels.** The agent's own merge moved level-1 walls, and drawcheck caught it.
- **Tread count.** Five warnings, which a spacing rule fixed.

The agent was unsure about these, and the owner should look at them:
- **Chamber of Commerce.** The data gives a thin band of level 0 and a thin strip of level 1 there, so the drawing has double walls where the art has one solid block.
- **Skipped flights.** It left out three 4-tread flights, at (303, 184), (292, 178) and (270, 216), with a `<desc>` note.
- **Shop labels.** Othon's Garments and Waag-Deeg's Magic may be swapped. On the low-resolution game map they share one leader.
- **Water.** The brief lists two water bodies, but none is drawn, since the folder has no water geometry. The brief should not list water the agent cannot draw.

## Criteria (SPEC 13)

`check` now measures these for any drawing in `zones/` (`tools/mapgen/criteria.py`). The table is in `build/mapgen/245/check/report.md`.

| # | criterion | result | pass |
|---|---|---|---|
| L1 | walls on the art's walls | best chamfer shift (11, 2) px, but the four quadrants give (11, 2), (11, 3), (9, 4) and (16, 16). The last is the search limit, so the offset is not consistent and L1 is judged at zero: within 4 px 0.261, p90 14.8 px, beyond 24 px 0.096. At (11, 2): 0.654, 14.4, 0.074. Floor IoU 0.417 at zero, 0.477 at the shift. Attempt 1's edges: 0.244, 18.3, 0.113 at zero and 0.548, 17.8, 0.063 at its shift | **miss** (≥ 0.60, ≤ 8, ≤ 0.05) |
| L2 | drawing true to the data | 0 drawcheck errors. Coverage L0 0.9998, L1 1.0; walls on the edge p95 0.35 yalm; edge covered p95 0.70 yalm | pass |
| L3 | exits reached | z6t0 → 110, z6t2 → 244, z6t4 → 246, zmru → 245: all touch drawn floor, no wall across | pass |
| L4 | known points inside | homepoint_1, homepoint_2, protowaypoint | pass |
| L5 | no roofs | largest spill piece 0.0 yalm² on L0, 0.01 on L1 | pass; reviewer |
| L6 | interiors | 13/13 sub-area bakes reach floor; 25 interior outlines drawn in `interiors`, rendered faint | pass |
| L7 | crossings | all 7 level-1 crossing pieces are in floor-L1 (cover 0.88 to 1.0), but none has the street edge under it in `walls-hidden` (hidden share 0.0 to 0.21). The agent left those edges out rather than hiding them | **miss** |
| L8 | stairs | 36 treads, all inside the 12 regions. 9 flights drawn and 3 skipped with a note. Stairwells are drawn | pass; reviewer |
| L9 | height reads | along the 11 walls with a rise over climb, 3 read in order. Where both sides are wider than w + 1 yalm: 5 of 8 points in order. On narrower terraces, mostly the 2-yalm level-1 bars: 54 of 121. The narrow-terrace samples sit within about a yalm of a wall stroke, so they are noisy, but the picture agrees: the crossbars do not read lighter than the sunken middle | **miss**; reviewer |
| L10 | hand work survives | G10 unit test passes. On 245, a test path in `buildings.art` survived `compose` C14N-equal; then `map.svg` was put back (`report2/l10.txt`) | pass |
| L11 | the agent never saw the art | `sandbox.verify`: no art file, pins match, grep clean | pass |
| L12 | simpler than attempt 1 | 23.0 wall vertices per 100 yalm (attempt 1: 267.4), 5.6% short segments (93.0%), 72% of wall length on the main axes (33%) | **miss**, only because L1 misses; all three numbers pass |
| L13 | human review | owner checklist | owner |

L1's miss by grid square, at zero shift (`check` lists these):

| grid | walls | wall px | within 4 px | share of the miss |
|---|---|---|---|---|
| G-9 | 2 | 985 | 0.24 | 0.21 |
| I-6 | 3 | 779 | 0.43 | 0.13 |
| G-10 | 5 | 560 | 0.23 | 0.12 |
| I-8 | 1 | 341 | 0.07 | 0.09 |
| J-5 | 2 | 369 | 0.34 | 0.07 |
| H-8, H-9, H-7 | 11 | 928 | 0.21 to 0.47 | 0.18 |

G-9 and G-10 hold the main street's west wall, which runs about 11 px (2.75 map units) west of the art's along the whole length. They also hold the crossbars. I-6 and I-8 are the east-side shop fronts and the Neptune's Spire Inn block. J-5 is the stairs up to Port Jeuno. The quadrant at (16, 16) is the south-east one: the shop fronts, the Chocobo Stables and the road to Rolanberry. There the art's thin shop outlines lie close together, so a chamfer shift can lock onto the wrong outline. I have not confirmed that this is the cause.

## Ranked problems and proposed fixes

1. **The walls follow the mesh, not the building lines (L1, L13).** The squared Douglas-Peucker trace keeps every nook over about a yalm. That is why the art's two straight street walls come out as a stepped line, and why p90 stays at 14 px even at the art's offset. Fix: tell the agent in PROMPT.md to draw a town's long walls as single straight lines fitted to the edge, not a simplification of it. Add a drawcheck measure to back it: the share of wall length in segments over 8 yalm, which should be at least 0.5 in towns. Then tighten `detail_vpm` from 40 to about 12 for towns. The edge-covered check (p95 ≤ 1 yalm) keeps the fitted lines honest.
2. **The sunken channel and crossbars are not drawn as the art draws them (L7, L9).** The art shows two long inner walls along the street, the channel between them, and crossbars as bars across it. The agent left the level-0 street edges under the bars out of both `walls` and `walls-hidden`, and drew no inner channel walls. Fix: brief.md should list the inner level-0 edges, the walls of the sunken channel from `edges.geojson`, as features to draw. PROMPT.md's level section should say to draw them, dashed in `walls-hidden` under each bar. drawcheck should warn when a crossing piece has no hidden wall under it, using the same test as `criteria.crossings`.
3. **The height shading is too heavy and reads wrong (L9).** The drop-shadow raster (502 seeds on L0) paints the street in dark brown gradients that are darker than anything in the art. The crossbars, at +6 yalm, do not stand out. Fix: in compose, halve `shading.drop.opacity` (0.45 to 0.2) and cap its width at 3 yalm in towns. Draw level-1 floors over the drop layer, so the bars sit on top as the lightest band. Then rerun L9.
4. **The Chamber of Commerce is double walls, not a block (L13).** The agent flagged this itself. Fix: PROMPT.md should tell the agent to draw a building whose walkable band is thinner than 2 yalm as one `buildings` block. The brief should list such blocks, found from the interior sub-areas whose footprint the street surrounds.
5. **drawcheck read stencils wrong.** Fixed in this step (see above). Without the fix, every agent will cut wall gaps at doors.
6. **L1's offset rule is fragile.** One quadrant at the search limit (16, 16) turned a consistent (11, 2) offset into "judge at zero". Fix in SPEC 13: leave out a quadrant with under 10% of the drawn wall pixels, or a quadrant whose best shift is at the search limit, and say so in the report.
7. **The labels are too heavy.** They are bold serif at the game map's size, while the art uses a light serif. This is a style-sheet question for Spalose (tokens `labels.*`), not an agent problem.
8. **The brief lists water the agent cannot draw.** Two water bodies are listed with no geometry in `agent-in`. Fix: brief.md should list only water that `walkable.geojson` carries, or the water geometry should go into the sandbox.

## How to reproduce

From the repo root, with `R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)`:

```
"${R[@]}" all 245 && "${R[@]}" agent-in 245 --force
# run a fresh agent on build/mapgen/245/agent-in/PROMPT.md (Claude Code subagent, read only agent-in)
"${R[@]}" drawcheck 245 && "${R[@]}" agent-out 245 && "${R[@]}" compose 245 && "${R[@]}" check 245
cd build/mapgen/245
i=1; for f in ../../../zones/245/map1/map.png attempt1/245.png ref/art.png ref/game.png; do
  magick $f -crop 1350x1500+450+400 +repage -resize 760x report2/p$i.png; i=$((i+1)); done
magick report2/p1.png report2/p2.png report2/p3.png report2/p4.png +append report2/side-by-side.png
magick \( ../../../zones/245/map1/map.png -resize 700x \) \( attempt1/245.png -resize 700x \) \( ref/art.png -resize 700x \) \( ref/game.png -resize 700x \) +append report2/full.png
magick \( ../../../zones/245/map1/map.png -crop 560x560+760+760 +repage \) \( attempt1/245.png -crop 560x560+760+760 +repage \) \( ref/art.png -crop 560x560+760+760 +repage \) +append report2/zoom-centre.png
cp check/overlay.png report2/
```

`attempt1/245.png` is a copy of attempt 1's assembled map, made before this step. The assembler that made it is gone.

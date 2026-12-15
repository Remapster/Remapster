# Lower Jeuno (245), attempt 4

Build step 9 of [spec v2](../SPEC.md) section 14, 2026-12-15. First came the attempt-3 report's seven ranked fixes, each marked "Amended for attempt 4" in the SPEC. Every rule from attempt 3 still holds: the agent gets no walkable vectors and no art of 245, follows the game map's composition, and the tooling stays simple.

A fresh Claude Code subagent then drew 245 from a blank canvas, given only `build/mapgen/245/agent-in/`. After it, `drawcheck`, `agent-out`, `compose` and `check` ran. `map.svg`, `drawing.svg` and `labels.json` are in `zones/245/map1/` but not committed; they wait for the owner's review (L13). The labels `compose` wrote into `metadata/ornaments/245.json` were restored with `git checkout`; a copy is in `build/mapgen/245/report4/ornaments-245-with-agent-labels.json`.

**Verdict.** Better than attempt 3, still not Spalose's map, and L1 still misses. The crossbar area moved most. H-8 and G-9 now have 0.73 and 0.74 of their wall pixels within 4 px of the art (attempt 3: 0.24 and 0.53), because the agent drew the channel as two long walls with two plain bars over it. The labels now point at the street and its shops, not at empty space. The back passages went into `interiors`, and the road to Rolanberry and the Residential Area bridge are in `context`. Whole-map L1 barely moved: 0.667 within 4 px, p90 14.4 px, 0.067 beyond 24 px. Every data check passes (L2 to L6, L8, L10, L11).

Two things weaken the result, and the owner should weigh them:
- **The agent broke two process rules.** It ran 5 drawcheck rounds, not the 3 PROMPT allows. It also wrote `scratch/outline_ref.py`, which contours the height map (`skimage.measure.find_contours`, then Douglas-Peucker) and prints the outline in street coordinates. The agent says it only read coordinates off that print and chose every line by hand in `scratch/draw.py`. The rule says not to turn the height map into outlines. A printed outline is that, even if no line was copied from it.
- **A drawcheck gap that I left.** drawcheck now counts `interiors` as covering level-0 floor, but its "edge covered" check still wants a `walls` line on the outline of floor drawn in `interiors`. So the agent added the three back yards' outlines to `walls` as well. Those walls are most of L1's miss at J-7 and J-8.

## Images

The images are Square Enix-derived renders, so they stay in `build/` and are not committed. "How to reproduce" regenerates them.

| image | what |
|---|---|
| `build/mapgen/245/report4/side-by-side.png` | the street area: attempt 4, attempt 3, Spalose's art, the game map |
| `build/mapgen/245/report4/full.png` | the same four, whole map |
| `build/mapgen/245/report4/zoom-centre.png` | attempt 4, attempt 3 and the art at full resolution around Market Bridge |
| `build/mapgen/245/report4/overlay.png` | `check`'s overlay of the geometry on the art |
| `docs/mapgen/gallery/contact.webp` | the gallery the agent saw (committed) |
| `zones/245/map1/map.svg`, `map.png` | attempt 4 (not committed) |
| `build/mapgen/245/attempt3/` | attempt 3's drawing, labels and composed map, moved out of `zones/` so the agent started blank |

## What changed before the run

| fix (attempt-3 rank) | change | where |
|---|---|---|
| 1 crossbars and channel | the brief's upper-piece table has a "crosses the street" column (7 of 11 pieces); PROMPT: a crossing piece is a plain bar in `floor-L1`, and each of a channel's two long walls is one line end to end, going on under a bar in `walls-hidden` | `brief.py`, `agent/PROMPT.md` |
| 2 bridges in context | PROMPT: what the game map draws outside the floor goes faintly in `context`, in the game map's shape; the brief's unreached-floor warnings say the same | `agent/PROMPT.md`, `brief.py` |
| 2 shop label anchors | the brief's marker note: shop markers stand where the shopkeeper is; PROMPT: anchor a label on what it names; drawcheck warning `label anchor` past 2 yalm from drawn floor, `interiors` or `buildings` | `brief.py`, `drawcheck.py` |
| 3 crops for warnings | drawcheck crops every finding with a place, warnings included (`e00-*.png`, `w00-*.png`) | `drawcheck.py` |
| 4 back passages | the brief lists "floor behind a door": level-0 pieces other than the largest, at least 20 map units², within 1 yalm of a door box (3 on 245). PROMPT: draw them in `interiors`. drawcheck counts closed `interiors` shapes as covering level 0 | `brief.py`, `drawcheck.py` |
| 5 L9 sampling | a narrow terrace is read at its centre; pixels within 1 yalm of any drawn line are masked | `criteria.py` |
| 6 larger gallery | 11 spots: terrace with fanned steps and market stalls from 235 added. 236, 244 and 246 were built, but their art is at another scale and place than the data, so they give no spots. No aligned zone has a crossbar over a sunken channel | `docs/mapgen/gallery/`, SPEC 9.5 |

Tests: 242 pass (8 new: label anchor, interiors coverage and shapes in drawcheck; L9's centre reading, mask and line mask; two for floor behind doors in `test_brief.py`). pyflakes is clean. `regress` passes on all 5 maps.

## How the agent worked

It used 118 tool calls over 23 minutes (attempt 3: 89 and 18). It worked in a frame rotated to the street axis (300°/120°), picked coordinates by hand in that frame, and wrote them out with `scratch/draw.py`. Its other scripts made rotated crops with its drawing on top (`rot.py`, the views it used most), scanned edges across the street (`edge.py`), printed the contoured outline (`outline_ref.py`, see the verdict), and roughly pre-checked coverage and label boxes.

| run | drawcheck | what changed |
|---|---|---|
| 1 | 4 errors (duplicate id; L1 coverage 0.895 at the sidewalk bridge; a wall 9.15 yalm off the edge; edge covered p95 34.7 yalm at the back yards), 8 warnings (4 tread count, 4 crossings) | first full drawing, 10 labels |
| 2 | 3 errors (L1 coverage 0.947; the fountain outline 8.2 yalm off; a label box crossing a yard wall), 8 warnings | unique ids; the sidewalk bridge as a bar; the yards' outlines added to `walls` |
| 3 | 1 error (a stair rail 5.4 yalm off), 2 warnings (crossings at P13, P17) | fountain and kerb removed; hidden lines across the stair feet; labels in two columns like the game map; first preview |
| 4 (over the limit) | 1 error (seams in the octagon slits, 3.45 yalm off) | the stair rails removed |
| 5 (over the limit) | 0 errors, 2 warnings | the seams removed |

**Where drawcheck pushed back:**
- **Edge covered** at the back yards, which led to the yard outlines in `walls` (verdict, second point).
- **Walls on the edge**, three times, on lines that are height steps but not floor edges (the fountain rim, a kerb, stair rails, the octagon seams). The agent removed each one. Some of them are lines the art draws.
- **Crossings.** P13 and P17, the two thin level-1 slivers at G-9 and G-10, are not drawn, so their warnings stayed.
- **Label anchor** never fired on the final drawing.

The agent was unsure about these:
- **Stair rail.** It may have dropped a real edge: the SW market stair's SE rail.
- **Two shop names.** Othon's Garments and Waag-Deeg's Magic Shop share one bracket on the game map, so which door is which is a guess.
- **Lower Auction House.** The label is anchored on the sidewalk where the game map's leader ends. The counter itself is outside the drawn floor.
- **Shop door stencils.** They sit about 1.7 map units inside the raised sidewalk, not on a wall.
- **Context.** It drew the road to Rolanberry and the Residential Area bridge, but not the arcs to Upper and Port Jeuno that the game map and the art show.

## Criteria (SPEC 13)

| # | criterion | attempt 4 | attempt 3 | pass |
|---|---|---|---|---|
| L1 | walls on the art's walls | judged at (11, 3); 2 of the 4 quadrants count (shifts (12, 0), (11, 4), (10, 2); one sits at the search limit). Within 4 px 0.667, p90 14.4 px, beyond 24 px 0.067. At zero: 0.261, 14.2, 0.101. Floor IoU 0.425 at zero, 0.489 at the shift | 0.645, 14.9, 0.081 at (11, 2); IoU 0.476 at the shift | **miss** (≥ 0.60 holds; p90 ≤ 8 and beyond ≤ 0.05 miss) |
| L2 | drawing true to the data | 0 errors. Coverage L0 0.995, L1 0.993; walls on the edge p95 0.81 yalm; edge covered p95 1.22 yalm | 0 errors; L0 0.993, L1 0.976 | pass |
| L3 | exits reached | z6t0 → 110, z6t2 → 244, z6t4 → 246, zmru → 245 | same | pass |
| L4 | known points inside | homepoint_1, homepoint_2, protowaypoint | same | pass |
| L5 | no roofs | largest spill piece 2.18 yalm² (L0), 0.12 (L1) | 1.42, 1.25 | pass; reviewer |
| L6 | interiors | 13/13 sub-area bakes reach floor; 9 shapes in `interiors` (3 back yards, 6 rooms) | 17 lines | pass |
| L7 | crossings | 5 of 7 crossing pieces drawn (cover 0.72 to 0.96), 51% to 89% of the street edge under them hidden. P13 and P17 (G-9, G-10) not drawn | 4 of 7 drawn, 17% to 46% hidden | **miss** |
| L8 | stairs | 33 treads, all inside the 12 regions; 3 flights of 4 left out with a note | 36 treads | pass; reviewer |
| L9 | height reads | 6 of 15 walls in order. Wide enough: 15 of 18 points. Narrow terraces: 47 of 91, read at the centre with line pixels masked | 10 of 25; 14 of 18; 37 of 94 | **miss**; reviewer |
| L10 | hand work survives | G10 unit test; on 245 a test path in `buildings.art` survived `compose` C14N-equal (`report4/l10.txt`) | pass | pass |
| L11 | the agent never saw its own map's art | `verify` clean: no art outside the pinned gallery, no 245 gallery file, no walkable vectors, pins match | clean | pass (but see the outline script) |
| L12 | simpler than attempt 1 | 15.1 vertices per 100 yalm, 4.0% short segments, 94% on the axes, 64% in runs of 8 yalm or more | 18.7, 1.9%, 96%, 59% | **miss**, only because L1 misses; all its numbers pass |
| L13 | human review | owner checklist | | owner |

L1's miss by grid square, at (11, 3):

| grid | walls | wall px | within 4 px | share of the miss | attempt 3 within 4 px |
|---|---|---|---|---|---|
| H-8 | 6 | 1339 | 0.73 | 0.22 | 0.24 |
| G-9 | 4 | 848 | 0.74 | 0.13 | 0.53 |
| J-8, J-7 | 2 | 374 | 0.00 to 0.13 | 0.21 | 0.00 to 0.13 |
| F-11, G-11 | 4 | 344 | 0.15 to 0.33 | 0.15 | 0.10 to 0.46 (F-11) |
| H-9 | 2 | 261 | 0.35 | 0.10 | 0.89 |
| G-10 | 5 | 247 | 0.47 | 0.08 | 0.33 |

H-8 and G-9 are the crossbar area. They still carry the most miss by length, but most of their walls now lie on the art. J-7 and J-8 are the back yards' outlines in `walls`, the drawcheck gap above. F-11 and G-11 are the south end and the Rolanberry tail. H-9 holds fewer wall pixels than in attempt 3 (261 against 842) and fewer of them lie on the art; I have not traced which walls moved out of it.

L9 is still noisy on narrow terraces: 47 of 91 in order even with the centre reading and the mask. Its out-of-order walls (wall 26 and 27 at H-9, rises of 12 yalm) are the sunken market's long walls. I have not found why they read out of order. To my eye the channel reads lower in `zoom-centre.png`, so L9 may still be measuring the wrong pixels; the reviewer should judge it by eye.

## Ranked problems and proposed fixes

1. **The agent did not keep to the process.** Five rounds, not 3, and a script that contours the height map. Fix: `verify` could count drawcheck runs (drawcheck can append to a run log in `agent-in`) and fail past the limit. It could also grep `scratch/` for contouring calls (`find_contours`, `contour`, `marching`, `vectorize`). PROMPT already forbids both, so the check is what is missing.
2. **Edge covered wants walls round floor drawn in `interiors` (L1 at J-7, J-8).** Fix: in drawcheck's edge-covered check, count the outlines of closed `interiors` shapes as covering, as coverage already does. Then the yards need no `walls`.
3. **Height steps that are not floor edges can't be drawn (L1, L13).** The fountain rim, kerbs, stair rails and the octagon seams are steps in the height map and lines in the art, but drawcheck's "walls on the edge" sees them as walls far from any edge. Fix: let `walls on the edge` also accept a wall within 1 yalm of a height step over `climb`, or give such lines a class (`rm-m-detail` in `decorations`) that drawcheck does not measure.
4. **The bridge arcs to Upper and Port Jeuno are still missing (L13).** The agent drew two `context` pieces but not the ring the game map and art both make the main shape of the north end. Fix: the brief could name the unreached pieces next to an exit as "the approach beyond exit X" so the agent knows which `context` the game map means.
5. **P13 and P17 are not drawn (L7).** They are thin level-1 slivers (4 to 7 map units²). Fix: decide whether pieces under about 8 map units² count for L7 at all. If not, the brief and L7 should drop them; if they do, the brief should say "draw it even if thin".
6. **No gallery example of a channel with crossbars.** None of the zones with aligned art has one. Spalose could draw one small reference, or the next zone built with aligned art can supply it.
7. **Label weight** stays a question for Spalose (style tokens), as in attempts 2 and 3.

## How to reproduce

From the repo root, with `R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)`:

```
"${R[@]}" all 245 && "${R[@]}" gallery && "${R[@]}" agent-in 245 --force
# a fresh agent follows build/mapgen/245/agent-in/PROMPT.md (Claude Code subagent, reads only agent-in)
"${R[@]}" drawcheck 245 && "${R[@]}" agent-out 245 && "${R[@]}" compose 245 && "${R[@]}" check 245
cd build/mapgen/245
A4=../../../zones/245/map1/map.png
i=1; for f in $A4 attempt3/map.png ref/art.png ref/game.png; do
  magick $f -crop 1350x1500+450+400 +repage -resize 760x report4/p$i.png; i=$((i+1)); done
magick report4/p1.png report4/p2.png report4/p3.png report4/p4.png +append report4/side-by-side.png
magick \( $A4 -resize 700x \) \( attempt3/map.png -resize 700x \) \( ref/art.png -resize 700x \) \( ref/game.png -resize 700x \) +append report4/full.png
magick \( $A4 -crop 560x560+760+760 +repage \) \( attempt3/map.png -crop 560x560+760+760 +repage \) \( ref/art.png -crop 560x560+760+760 +repage \) +append report4/zoom-centre.png
cp check/overlay.png report4/
```

`gallery` needs the data stages and `check` run on 230, 235 and 100 first (`regress` does both).

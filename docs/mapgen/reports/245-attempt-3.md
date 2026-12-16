# Lower Jeuno (245), attempt 3

Build step 8 of [spec v2](../SPEC.md) section 14, 2026-12-15. The SPEC was amended first, following the owner's direction after attempt 2 (sections 0, 9.1, 9.2, 9.5, 10.2 and 13, each marked "Amended for attempt 3"):
- The agent no longer gets the walkable area. It draws from the texture map, the height map and the game map.
- It learns the style from a gallery of other zones (`docs/mapgen/gallery/`, no 245 crops).
- It follows the game map's composition.

A fresh Claude Code subagent then drew 245 from a blank canvas, given only `build/mapgen/245/agent-in/`. After it, `drawcheck`, `agent-out`, `compose` and `check` ran. `map.svg`, `drawing.svg` and `labels.json` are in `zones/245/map1/` but not committed; they wait for the owner's review (L13). So is the change `compose` made to `metadata/ornaments/245.json` (the agent's labels): a copy is in `build/mapgen/245/report3/ornaments-245-with-agent-labels.json`.

**Verdict.** This is the closest attempt yet in look, but it still misses L1, so it is not Spalose's map yet. Drawing from pictures worked. The agent ruled long straight street walls (59% of wall length in runs of 8 yalm or more, 96% on the street axes). It drew the Chamber of Commerce as one block, as the art does. With the lighter shadow, the street reads as a light street with a darker sunken middle, not as brown blots. Every data check passes (L2 to L6, L8, L10, L11).

What still separates it from the art:
- **The east side.** The shop fronts and the pillar notches are still stepped, so L1 misses: at the art's offset 0.65 of the walls lie within 4 px, but p90 is 15 px and 0.08 lie beyond 24 px.
- **Crossbars.** They are still not drawn as bars with dashed street edges under them (L7). Three of the seven crossing pieces are not drawn at all.
- **Composition.** The agent dropped the bridges to Upper and Port Jeuno. The game map and the art both show them as a large ring. It also anchored the shop labels on markers in empty space east of the street, so their leaders point at nothing.

The fixes are problems 1 to 4 below.

## Images

The images are Square Enix-derived renders, so they stay in `build/` and are not committed. "How to reproduce" regenerates them.

| image | what |
|---|---|
| `build/mapgen/245/report3/side-by-side.png` | the street area: attempt 3, attempt 2, Spalose's art, the game map |
| `build/mapgen/245/report3/full.png` | the same four, whole map |
| `build/mapgen/245/report3/zoom-centre.png` | attempt 3, attempt 2 and the art at full resolution around Market Bridge |
| `build/mapgen/245/report3/overlay.png` | `check`'s overlay of the geometry on the art |
| `docs/mapgen/gallery/contact.webp` | the gallery the agent saw (committed) |
| `zones/245/map1/map.svg`, `map.png` | attempt 3 (not committed) |
| `build/mapgen/245/attempt2/` | attempt 2's drawing, labels and composed map, moved out of `zones/` so the agent started blank |

## What changed before the run

| change | where |
|---|---|
| `walkable.geojson` and `edges.geojson` are out of `agent-in`; `verify` fails if they appear. `features.geojson` (RID boxes, marker points) and `stairs.geojson` (texture-map boxes) stay | `sandbox.py`, SPEC 9.1 |
| the viewer's walkable overlay became `--over steps`: blue where the height map ends or steps more than 1 yalm | `agent/view.py` |
| the gallery: 9 pairs from 230, 235 and 100 (street walls, plaza, junction, raised walk, building blocks, bridge, stairwell, natural edge, pond), pinned in `agent-in`, target zone left out and checked | `gallery.py`, `docs/mapgen/gallery/`, SPEC 9.5 |
| PROMPT: the game map is the composition; hand-drawn look; fitted straight town walls; channel walls; hidden walls under bridges; thin buildings as blocks | `agent/PROMPT.md`, SPEC 9.2 |
| `drawcheck` warnings `long walls` (under half the length in 8-yalm runs, towns) and `crossings` (street edge under an upper floor not hidden) | `drawcheck.py` |
| drop shadow opacity 0.45 to 0.2, width at most 3 yalm in towns | `tokens.json`, SPEC 10.2 |
| L1's offset rule ignores quadrants with under 10% of the wall pixels or a shift at the search limit | `criteria.py`, SPEC 13 |
| the brief lists only water that floor touches, and points interiors at the `sub_area` boxes | `brief.py` |

## How the agent worked

It used 89 tool calls over 18 minutes, against 60 calls and 7 minutes for attempt 2. It chose every shape by hand. It worked in a frame rotated to the street and read coordinates off rotated crops and row profiles of the height map. `scratch/build.py` holds those hand-picked rectangles and polygons and writes the SVG. The other scripts make rotated crops (`rot.py`), height profiles along the street (`prof.py`), the labels, and rough copies of drawcheck's checks. This is the drawing the prompt asks for: lines chosen by the agent, not an outline of the data.

| round | drawcheck | what changed |
|---|---|---|
| draft 1 (no labels) | 2 errors (L1 coverage 0.919; walls on the edge, max 8.9 yalm), 12 warnings (4 tread count, 7 crossings, 1 over-detail) | first shapes |
| draft 2 | 0 errors | removed walls that were only height steps; widened the walkway's level-1 piece; dropped the Chamber balcony, which spilled |
| first full drawing | 0 errors, 7 warnings (6 crossings, 1 over-detail at 12% short segments) | 10 labels |
| round 1 | 0, 7 crossings | shared edges made one line; crossbar pillar notches made single steps; nooks under 1.5 yalm dropped. Removing the thin hedge walk raised an edge-covered error (p95 2.65 yalm), so it went back |
| round 2 | 0, 7 crossings | the tail to Rolanberry ends at the zone line; stopped |

**Where drawcheck pushed back:**
- **Coverage and walls on the edge** in the first draft. Without the walkable vectors, the agent's first floor missed 8% of level 1 and had one wall 8.9 yalm off. drawcheck's errors and crops told it where, and it fixed both in one round.
- **Edge covered** stopped it removing the hedge walk. It now reads as a stray line west of the north plaza.
- **Crossings.** The 7 warnings stayed to the end. The agent drew some hidden edges under the walkway and the two bridges (17% to 46% of the edge under each), not all.
- **Height steps.** The agent noticed that drawcheck's reference edge is where floor ends, not where it steps. So it left some street-to-walkway steps and stair sides unwalled and let the tone show them.

The agent was unsure about these, and the owner should look at them:
- **Unwalled steps.** The steps it left unwalled may need lines back.
- **Hedge walk.** The line west of the north plaza.
- **Fountain and well.** The fountain is drawn as a block outline, and the well is left as a hole.
- **Back passages.** The three passages behind the east shops are drawn as street.
- **"Holy Owen's Square".** The label is hard to read on the game map.
- **Stairs.** Three flights rest on the height ramp only, with no confirmation in the texture map.

## Criteria (SPEC 13)

| # | criterion | result | pass |
|---|---|---|---|
| L1 | walls on the art's walls | Best shift (11, 2). Quadrants NE (11, 3) and SW (9, 3) count. NW (5.6% of pixels) and SE (6%, at the limit) are left out. So the offset is consistent and L1 is judged there: within 4 px 0.645, p90 14.9 px, beyond 24 px 0.081. At zero: 0.251, 14.1, 0.113. Floor IoU 0.416 at zero, 0.476 at the shift. Attempt 2 under the same rule: 0.654, 14.4, 0.074 | **miss** (≥ 0.60 holds; p90 ≤ 8 and beyond ≤ 0.05 miss) |
| L2 | drawing true to the data | 0 errors. Coverage L0 0.993, L1 0.976; walls on the edge p95 0.89 yalm; edge covered p95 1.24 yalm | pass |
| L3 | exits reached | z6t0 → 110, z6t2 → 244, z6t4 → 246, zmru → 245 | pass |
| L4 | known points inside | homepoint_1, homepoint_2, protowaypoint | pass |
| L5 | no roofs | largest spill piece 1.42 yalm² (L0), 1.25 (L1) | pass; reviewer |
| L6 | interiors | 13/13 sub-area bakes reach floor; 17 interior lines | pass |
| L7 | crossings | 4 of 7 crossing pieces drawn (cover 0.85 to 0.98), with 17% to 46% of the street edge under them hidden. The walkway at H-7 and the small pieces at H-9 and G-10 are not drawn | **miss** |
| L8 | stairs | 36 treads, all inside the 12 regions, 3 short flights left out with a note | pass; reviewer |
| L9 | height reads | 10 of 25 walls with a rise over climb read in order. Where both sides are wide enough: 14 of 18 points (attempt 2: 5 of 8). On narrow terraces: 37 of 94, mostly the level-1 walkway walls, where the sample sits near a stroke | **miss**; reviewer |
| L10 | hand work survives | G10 unit test; on 245 a test path in `buildings.art` survived `compose` C14N-equal (`report3/l10.txt`) | pass |
| L11 | the agent never saw its own map's art | `verify` clean: no art file outside the pinned gallery, no 245 gallery file, no walkable vectors, pins match | pass |
| L12 | simpler than attempt 1 | 18.7 vertices per 100 yalm (attempt 2: 23.0, attempt 1: 267), 1.9% short segments (5.6%, 93%), 96% of wall length on the axes (72%, 33%), 59% in runs of 8 yalm or more (46%) | **miss**, only because L1 misses; all its numbers pass |
| L13 | human review | owner checklist | owner |

L1's miss by grid square, at (11, 2):

| grid | walls | wall px | within 4 px | share of the miss |
|---|---|---|---|---|
| H-8 | 17 | 378 | 0.24 | 0.17 |
| G-10 | 8 | 304 | 0.33 | 0.12 |
| G-9 | 11 | 408 | 0.53 | 0.11 |
| J-8, J-7 | 2 | 383 | 0.00 to 0.13 | 0.21 |
| H-10, F-11 | 2 | 372 | 0.10 to 0.46 | 0.16 |
| H-9 | 5 | 842 | 0.89 | 0.06 |

H-9 holds the long west wall, which now sits on the art's wall (0.89 within 4 px). H-8, G-9 and G-10 are the crossbar and pillar area: 36 short walls drawn as notches, where the art draws two straight channel walls and plain bars. J-7 and J-8 are the back passages behind the east shops. They are walkable but reached only through doors, and the agent drew them as floor with walls. The art draws shop outlines there, not walled passages. H-10 and F-11 are the south end and the Rolanberry tail.

## Ranked problems and proposed fixes

1. **The crossbar area is still notches, not a channel with bars (L1, L7).** The agent saw the steps in the height map but had no way to tell a pillar from a bar. Fix: add a gallery pair of a sunken channel with crossbars from another zone, if one exists among the zones with art. Otherwise give the brief the upper pieces' boxes as "bars over the street": each is a bar of floor-L1 with the street edge under it dashed. PROMPT could then say: the channel's two long walls are single lines from end to end, and the bars cross over them.
2. **Composition: the bridges and the shop anchors (L13).** The game map shows the ring of bridges to Upper and Port Jeuno and the shops beside the street. The agent drew no `context` and anchored the shop labels on markers in empty space. Fix:
   - PROMPT should say that what the game map draws outside the walkable floor (bridges, approaches) goes in `context`.
   - The brief's marker table should say that shop markers stand where the shopkeeper is, not where the label goes.
   - drawcheck could warn when a label's leader ends more than 2 yalm from any drawn floor, building or interior.
3. **Three crossing pieces are not drawn, and the hidden edges are partial (L7).** The `crossings` warning gave a position but no crop. Fix: drawcheck should make a crop for each crossings warning, as it does for errors, so the agent sees the piece and the edge under it.
4. **Back passages drawn as street (J-7, J-8).** The agent drew the three passages behind the east shops as walled floor. They are reachable only through shop doors, and the art draws shop outlines there. Fix: the brief should list floor that is reached only through doors, and PROMPT should say to draw it faintly in `interiors` with the shops, not as street.
5. **L9's narrow-terrace samples are noisy.** 57 of 94 narrow points read out of order, mostly 1 to 2 yalm from a wall stroke on the level-1 walkway. Fix: sample narrow terraces at their centre line and skip any pixel within 1 yalm of a drawn line.
6. **The gallery is small.** It has 9 pairs from three zones, and only two zones (230, 235) are towns. More zones with art need the data stages run first (`all <map>`). Adding 236 (Port Bastok) or 231 (Northern San d'Oria) would give a sunken street and more bridges.
7. **Label weight** stays a question for Spalose (style tokens), as in attempt 2.

## How to reproduce

From the repo root, with `R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)`:

```
"${R[@]}" all 245 && "${R[@]}" gallery && "${R[@]}" agent-in 245 --force
# a fresh agent follows build/mapgen/245/agent-in/PROMPT.md (Claude Code subagent, reads only agent-in)
"${R[@]}" drawcheck 245 && "${R[@]}" agent-out 245 && "${R[@]}" compose 245 && "${R[@]}" check 245
cd build/mapgen/245
A3=../../../zones/245/map1/map.png
i=1; for f in $A3 attempt2/map.png ref/art.png ref/game.png; do
  magick $f -crop 1350x1500+450+400 +repage -resize 760x report3/p$i.png; i=$((i+1)); done
magick report3/p1.png report3/p2.png report3/p3.png report3/p4.png +append report3/side-by-side.png
magick \( $A3 -resize 700x \) \( attempt2/map.png -resize 700x \) \( ref/art.png -resize 700x \) \( ref/game.png -resize 700x \) +append report3/full.png
magick \( $A3 -crop 560x560+760+760 +repage \) \( attempt2/map.png -crop 560x560+760+760 +repage \) \( ref/art.png -crop 560x560+760+760 +repage \) +append report3/zoom-centre.png
cp check/overlay.png report3/
```

`gallery` needs the data stages and `check` run on 230, 235 and 100 first (`regress` does both).

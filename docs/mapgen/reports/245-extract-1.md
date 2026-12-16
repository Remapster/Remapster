# Lower Jeuno (245), extraction 1

Step 1 of the owner's new pipeline ([SPEC](../SPEC.md) section 16), 2026-12-15. An agent trims the zone's visual geometry until every walkable floor is visible from above. A script then replays its trim into the texture and height maps. This report is for step 2, the owner's review. The drawing step has not changed.

**Verdict.** It passes. A fresh agent, given only the tools and `tools/mapgen/agent/EXTRACT.md`, made two layers, `ground` and `upper`. Each shows 98.9% of its walkable floor, and 98.9% of all walkable floor is visible in one of them. The old fixed cut showed 93.4%. Three of the five problems were trimming faults and are fixed: the shops, the fountain and the stairs. The arcs are kept, with a question about how much of them to keep (see "Open questions"). The Tenshodo chain was already whole in the old pictures, so that break came from the drawing.

## What was built

- `tools/mapgen/extract.py`, run as `python -m tools.mapgen extract <action> 245`:
  - `view` renders the whole map or a crop with the current trim: texture, height, or `cover`. `cover` paints the target floor green where it is visible and red where something hides it, labelled with the hiding mesh's id.
  - `meshes` lists the meshes over a box or a point, highest first, with ids, names, heights and what the trim does to them.
  - `cover` gives coverage per layer and overall, and the largest hiders.
  - `build` replays `trim.json` without the agent.
  - `sheet` writes the review images.
- The visibility target is our own Recast bake: every reached floor span of the main bake and the 13 sub-area bakes, 6,572 m.u.². A span counts as visible when the top surface over it, or within one span (0.25 yalm) of its centre, is at most 1.5 yalm above its floor.
- `texture.render` now also returns the instance id of the top surface, and it can spare chosen triangles from the cut. `mmb.Placed` records its placement index, so a mesh has a stable id, `<source>:<placement>`.
- The trim file is `zones/245/map1/trim.json`: per layer, the target floor, then cuts, drops and keeps, each with a reason.
- **Storage.** I put the outputs in a subfolder, `zones/245/map1/extract/`: `texturemap.<layer>.webp` (8192 px, gitignored) and `heightmap.<layer>.webp` (2048 px, committed), all lossless WebP with sidecars that carry the layer's coverage. The subfolder keeps them apart from `heightmap.L0`/`L1`, which the unchanged drawing step still reads.
- Tests: 5 new in `test_extract.py` (selectors, drop and keep, cut boxes, a roof hiding a floor until it is cut or dropped, keep beating the cut). All 247 pass.
- SPEC section 16 and build step 10.

## Coverage

| layer | target floor | visible | hidden | empty |
|---|---|---|---|---|
| ground: main floor ≤ 3 yalm, every sub-area but 458, 459, 466, and the Inn/Tenshodo box | 5,194.6 m.u.² | **98.87%** | 1.08% | 0.05% |
| upper: main floor ≥ 3 yalm, sub-areas 458, 459, 466 | 1,377.0 m.u.² | **98.86%** | 0.97% | 0.17% |
| all reached floor, visible in some layer | 6,571.6 m.u.² | **98.87%** | | |
| before: the old fixed cut (L0, L1 at floor + 3) | 6,571.6 m.u.² | 93.35% | | |

By sub-area, before and after: the lower shops 460 went from 10% to 98.5%, 461 from 6% to 99.0%, 463 from 94% to 98.9%. The Meadhouse, 462, went from 63% to 97.5%, and the house, 465, from 73% to 95.6%. The rest are 96% or more. Before, a layer's floor surface was its highest floor, so the cut kept the +6 walkway and upper shops wherever they stood over the -6 floor.

What stays hidden: 28 m.u.² of -6 passage under the stair landings at -2 in the two stairwells, (250..256, 257..261) and (226..231, 298..303). This is floor stacked within one layer. A third layer would expose it, and the agent judged it not worth one.

## The five problems

1. **Shops, Meadhouse, Chocobo Stables: fixed.** The lower shops (sub-areas 460, 461, 463, floor at -6) sat under the +6 walkway slabs and the upper shops, 458 over 461 and 459 over 460. They now show in `ground`, with their ceilings dropped, and the upper shops show in `upper`. The Meadhouse (462, around (272, 256)) was 37% hidden under the walkway slab and its dome. The Stables (454) lost a roof beam in `ground`. Their upstairs room (466, +6) is roofless in `upper`.
2. **Tenshodo: was not a trim fault.** The chain was 97 to 99.9% visible before, and it still is, all in `ground`: the Inn door at (300, 210), the back corridor (305..320, 212..224), the stairs down at (316..324, 222..238), the Tenshodo hall (456, -6), the inner room (457). The trim drops two small ceilings. The break in attempt 4 came from the drawing.
3. **Fountain: fixed.** `funsui` (0:45, at (275, 204)) rises to 7.2 yalm, so the cut sliced off its centrepiece. It is now kept whole.
4. **Arcs: kept.** The ring round the central tower (`tower_f1`, `tower_f2`, the south part of 0:306) and the wide band north of the tower are kept in `ground`. The band's two edges are the game map's Residential Area arcs. The ring has a gap at the gate, because that piece is an arch over walkable floor.
5. **Stairs: fixed.** The stairways are not reached floor: reach stops at the zone lines. So the floor-relative cut dropped them once they rose 3 yalm above the tower floor. `kaidan` (Upper Jeuno) is now kept to (257, 122), where it passes under the rampart, and `kaidan2` (Port Jeuno) to (368, 188). Their first metres by the tower arch over the tower floor, so the cut still takes those.

## Open questions for the owner

1. **How much of the arc band to keep.** In `ground` the band is a wide paved road at up to +122 yalm, not two lines. It covers the south half of the bridge to the Residential Area (300..322, 130..165). `upper` shows that bridge whole. The other choice is to keep only the band's edge walls.
2. **The height maps' range.** Each height map spanned its own lowest to highest surface. In `ground` that was -48 (the Rolanberry field in the south-west corner) to +122 (the band): 0.67 yalm per 8-bit step, too coarse for 0.25-yalm treads. Settled by the amendment below.
3. **Shop names.** The agent named the lower shops from their mesh names. Which one is Waag-Deeg's and which is Gems by Kshama is a guess. This matters for labels later, not for the maps.

## Amendment: fixed height range and scenery (owner, 2026-12-15)

The owner accepted the extraction and settled open questions 1 and 2:
- **Height range.** A layer's height map now spans its walkable floor range, padded 8 yalm below and 16 yalm above, the same for every zone. 8 yalm below catches a pit or channel bed a storey (about 6 yalm) under the lowest floor. 16 yalm above holds a two-storey building with its roof; 245's shops reach +11 to +14 over a +6 floor. Heights outside the range are clamped to its end colours, and the sidecar's `range` records what was clamped.
- **Scenery.** `trim.json` can now tag meshes as `scenery`. They still render, and they can never set the height range, because the range comes from walkable floor only. On 245 the `ground` layer tags the Upper Jeuno and Residential Area band and rampart (0:21 to 0:24, 0:225, 0:226), the tower ring (0:14, 0:15, 0:306) and the two stairways past the zone lines (0:19, 0:20). The agent was not rerun: the trim is unchanged apart from these tags.

| layer | walkable floor | stored range | yalm per step | clamped below / above (share of drawn pixels) |
|---|---|---|---|---|
| ground | -6.0 to 6.05 | -14.0 to 22.05 | 0.141 (was 0.667) | 3.8% / 35.5% (above: the band; below: the field corner) |
| upper | 3.0 to 12.85 | -5.0 to 28.85 | 0.133 (was 0.239) | 13.4% / 0% (the sunken middle and the field, shown as context) |

Coverage is unchanged: 98.87% and 98.86%.

## Review sheet

The images are Square Enix-derived renders. They stay in `build/` and are not committed.

| image | what |
|---|---|
| `build/mapgen/245/extract/sheet/layer-ground.png`, `layer-upper.png` | per layer: texture map, height map, coverage overlay |
| `build/mapgen/245/extract/sheet/spot-shops.png` | the Meadhouse and the stacked shops, before (top) and after (bottom): texture, height and cover per layer |
| `build/mapgen/245/extract/sheet/spot-stables.png` | Chocobo Stables and its upstairs room |
| `build/mapgen/245/extract/sheet/spot-tenshodo.png` | Inn, back room, stairs, secret room |
| `build/mapgen/245/extract/sheet/spot-fountain.png` | the fountain |
| `build/mapgen/245/extract/sheet/spot-arcs.png` | the tower ring and the Residential Area arcs |
| `build/mapgen/245/extract/sheet/spot-stairs.png` | the stairs to Upper Jeuno and Port Jeuno |
| `build/mapgen/245/extract/ground.cover.png`, `upper.cover.png` | full-map coverage overlays, 2048 px |
| `build/mapgen/245/extract/agent-notes.md` | the agent's notes: every removal and keep, and its doubts |

"Before" is the section 7 fixed cut (target: main level 0 plus every sub-area, and main level 1; cut at floor + 3 yalm) replayed with the same renderer. The spots' boxes are in `metadata/mapgen/245.json`, `review_spots`.

## How the agent worked

It was a fresh Claude Code subagent. It got the brief and the tools, and no source code, SPEC or earlier reports. It made 99 tool calls over 16 minutes. It found the stacking through the hider lists and the `--at` mesh stacks, chose a split by height over a layer per stacked room, and checked the old texture maps for Tenshodo before concluding the chain was already whole. It kept to the rules: it wrote only `trim.json`, its notes, and scratch scripts in `build/mapgen/245/extract/scratch/`.

## How to reproduce

```
R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)
"${R[@]}" all 245                 # if the bake, reach and frame are not built
"${R[@]}" extract build 245       # replays zones/245/map1/trim.json (about 20 s)
"${R[@]}" extract sheet 245       # the review images (about 17 s)
```

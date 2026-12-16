# Lower Jeuno (245), attempt 1

Build step 5 of [spec v1](../SPEC-v1.md) section 12, 2026-12-14. The pipeline ran end to end on 245: `all`, then the styling agent, then `stylecheck`, `assemble` and `check`. The SVG is not in `img/svg/` yet; it waits for the owner's review (G12).

**Verdict.** The tooling holds up: the agent stayed inside its contract on the first try and `check` passes. The map, though, is not yet one a reader would take for Spalose's. The street is in the right place and shape, but its walls are ragged where the art's are ruled lines. The crossbars do not read as crossings, the Chamber of Commerce block is missing, and the callouts float with no leaders. Problems 1-4 below are the work for attempt 2.

## Images

The images are Square Enix-derived renders, so they stay in `build/` and are not committed. Regenerate them with `python -m tools.mapgen all 245`, then the commands in "How to reproduce".

| image | what |
|---|---|
| `build/mapgen/245/report/side-by-side.png` | the street area: generated SVG (rendered), Spalose's art, the game map |
| `build/mapgen/245/report/full-triptych.png` | the same three, whole map |
| `build/mapgen/245/report/zoom-centre.png` | generated against the art at full resolution, around Market Bridge |
| `build/mapgen/245/report/overlay.png` | `check`'s overlay of the geometry on the art |
| `build/mapgen/245/out/245.svg`, `245.png` | the generated map |
| `build/mapgen/245/agent/candidates.png` | what the agent saw |

## Criteria (SPEC 1.3)

| # | criterion | result | pass |
|---|---|---|---|
| G1 | street outline on the art's walls | edge lines within 4 px 0.244, p90 18.3 px, beyond 24 px 0.113 (fill edge 0.264, IoU 0.41). At the art's best shift (12, 2) px: 0.548 within 4 px | **miss** (target ≥ 0.60, ≤ 8, ≤ 0.05) |
| G2 | alignment against the client map | best edge shift (1, 16) px | reported, not gated (step 1) |
| G3 | exits reached | z6t0, z6t2, z6t4 (and z6t1, z6t3, z6t5, zmru, zmrr) at distance 0 | pass |
| G4 | known points inside | homepoint_1, homepoint_2, protowaypoint at 0 | pass |
| G5 | no roofs in the fill | 2213.6 m.u.² outside the art's walls: the west strip (art offset) and the east walkway, both explained in the findings. No roof seen in `R0_L0` or the fill | review: pass from the tooling side, owner to confirm |
| G6 | interiors separate | 13/13 | pass |
| G7 | crossings drawn as crossings | 8 crossings: 7 reached level-1 pieces pass, with the street edge under them in `walls.gen.hidden`. U8 (`unreached.0.995795fd`) is classed `context`, not `bridge`, because it is the top of a closed box (finding "crossbars") | **open**: the agent is right, but the check reads "agent" (problem 6) |
| G8 | top-down render usable | `render/R0_L0.png` shows the street under the crossbars | pass (step 2 review) |
| G9 | styling inside its limits | stylecheck: 0 errors, 0 warnings, 0 orphans, 27 of 72 candidates classed | pass |
| G10 | hand work survives | unit test `test_hand_work_survives` (C14N-equal across two regenerations). `img/svg/245.svg` does not exist yet, so the run on 245 had nothing to carry over | pass (test); the run waits for a committed SVG |
| G11 | open findings explained | 5 of 5 in `metadata/mapgen/245.json`, summarised below | pass |
| G12 | human review | checklist below | **owner** |

The runtime target is met: `all 245` takes about 20 s, `check` 11 s of it.

## Findings (G11)

- **West strip.** It is mostly the art's offset, not floor. The art sits about (12, 2) px east and south of the game transform over the whole map. With that shift taken out, the street's west edge lies on the art's west wall. The water plane lies behind that wall, whose top is at +8.1.
- **Crossbars.** They are walkable. The bands on the east side are level-1 bridges at +6, from the east walkway over the passages down to the lower shops. Two are decks at street level over the sunken middle. U8 (the check calls it U7, problem 7) is the top of a closed box by the south home point. It is not walkable, and the street inside it is boxed in.
- **East walkway.** It is a walkway at +6.1, about 2.5 yalm wide, beside the street, with a railing on its street side. It is part of the street piece, and the wall between them is drawn as inner edges.
- **Water plane.** W1 and W0 (h -6 and -4) touch no reached floor, so they are not in the geometry. The art shows parchment there, and you cannot wade into them in a town.
- **zmru/zmrr.** These are the Mog House entrance. The corridor end is cut there and gets the Residential Area exit ornament, which matches the art's arrow.

## The styling agent

The agent was a fresh Claude Code subagent (Q7). It was given only `tools/mapgen/agent/PROMPT.md`, the bundle path and the map key. It ran the full 3 rounds and wrote `metadata/mapgen/245.style.json`. `assemble` then wrote its labels into the `generated` section of `metadata/ornaments/245.json`.

**What it decided:**
- **Holes H1-H18: `drop`.** These are piers, the statue block, stair housings and props. The art draws them as outlined, unfilled blocks, which the hole's own edge already gives. `building` would fill them gold, and the art keeps gold for the Chamber of Commerce.
- **Unreached shapes U1-U5 and U7: `context`.** These are the passages to Port Jeuno, the Upper Jeuno arc, the Residential road and the south gate boxes.
- **U6 and U9: `drop`.** U6 is the unreached part of a shop, U9 a wall top at +15.
- **U8: `context`, with a note** explaining why it is not a bridge.
- **Segments.** It changed all 17 `water_edge` segments of the west street wall to `wall_built`.
- **No stencils.**
- **Labels.** It wrote the art's 8 building callouts and 2 place names, at the art's text positions, with leaders.

**What it got right:**
- It read the check findings and used them. U8 is correctly not a bridge, and the west wall is correctly a built wall, not a water edge.
- Every decision has a note, and the file passed stylecheck at the end of each round.
- It did not repeat the generated exit labels.
- Its label placement matches the art closely (see the side-by-side).

**What it got wrong or could not do:**
- **Shop pairings are partly guesses.** Othon's Garments and Waag-Deeg's Magic Shop both point at I4/I9, and which is which is a guess. Gems by Kshama is on I5/I11 without knowing which.
- **Round 1 used `building` on holes.** That gave gold blocks the art does not have. It found the mistake by comparing with the art and fixed it in round 2, which is how the loop is meant to work.
- **The Chamber of Commerce gold block is missing.** It is a shop interior, and interiors cannot be classed `building` (problem 4).
- **Its leaders are ignored.** `assemble` does not draw `leader` (problem 5).
- **It reported six gaps in the contract.** These are folded into problems 4-7 and 10:
  - the G7 note wording;
  - leaders and `\n`;
  - `drop` on a hole that the art outlines;
  - the brief and check numbering;
  - the banner (furniture);
  - the "one file" wording, given that `assemble` writes the ornaments.

## Problems, ranked

1. **Town walls are drawn raw.** The outline and inner edges follow every prop, railing post and step nose. The east side of the street is a ragged band where the art has two straight ruled lines, and the same holds for the shop fronts (`zoom-centre.png`). This is the biggest visual gap and a large part of the G1 miss.
   *Fix:* in `assemble` for towns and dungeons, simplify each edge (Douglas-Peucker at about 0.75 map units). Snap segment directions within 10° of the street's two main axes onto them. Drop inner edges shorter than 2 units that end in nothing. Re-measure G1 before and after, and keep the raw edges in the bundle for `check`.
2. **G1 misses: 0.24 within 4 px, against 0.60.** Most of the gap is the art's (12, 2) px offset (0.55 with it removed). Most of the rest is problem 1.
   *Fix:* fix 1 first. Then ask the owner whether G1 for 245 should be judged at the art's shift, since the art is off the game transform over the whole map (151_1's shift is (0, 1)).
3. **Crossbars do not read as crossings.** The art draws Market Bridge and the other crossbars as bands across the street, each with two strong edges. Ours fills level-1 pieces in the floor colour with thin outlines, so they vanish into the street, and only the dashed hidden edges show where they are.
   *Fix:* draw level-1 pieces with the bridge look that SPEC 9.2 already asks for: `building` strokes on both long sides, a slightly lighter fill, and the level-0 edge under them hidden as now.
4. **No outlined-block class, and interiors cannot be `building`.** The art outlines piers and gate boxes without filling them, and fills one shop (the Chamber of Commerce) gold. The agent could only `drop` the first, leaving the bare hole edge, and could not do the second at all.
   *Fix:* add a class `block` (building outline, no fill) for holes and unreached shapes. Allow `building` on interiors. Update `classes.json`, the schema enum and PROMPT.md.
5. **Labels have no leaders, and `\n` is ignored.** Callouts sit well away from their shops with nothing joining them. "Chamber of / Commerce and Industry" cannot be split as the art does, and two shops cannot share a bracketed leader.
   *Fix:* draw the ornament format's `leader` polyline in `draw.label_svg`, and split the text on `\n` before wrapping. The shared bracket can wait: two leaders that meet are close enough.
6. **G7 cannot pass when a geometric "crossing" is not a crossing.** U8 is a closed box top, and the agent was right not to class it `bridge`. PROMPT.md says a note is acceptable, but `check` still reads "agent".
   *Fix:* G7 passes a crossing classed anything but `bridge` when it has a note, and lists it for the reviewer as "agent: not a crossing". Also tighten `span_kind`: a cover whose street underneath is enclosed on all sides is a box, not a crossing.
7. **Candidate numbering differs between the brief and the check.** The brief labels unreached shapes by rank (U8), while the check report and the findings use component numbers (U7). That mismatch cost the agent a round.
   *Fix:* the check report and `structure.png` print the stable id next to every short label, and the findings in `metadata/mapgen/<map>.json` refer to stable ids.
8. **Interiors are noisy blobs.** The art draws shops as simple rectangles.
   *Fix:* draw an interior as its minimum rotated rectangle when that covers at least 85% of its area, otherwise simplified as in fix 1.
9. **Stairs are heavier than in the art.** Every flight inside the street is drawn with its treads, but the art leaves most of them out and marks only the big stairwells.
   *Fix:* allow `drop` on flights. In towns, draw treads at least 2 units apart and skip flights of 4 or fewer treads by default.
10. **Neighbouring districts are partial.** The art draws Upper Jeuno's ring and the cross-roads as strong context lines. We only have the unreached fragments inside the frame, drawn faint.
    *Fix (later):* a context layer drawn from the neighbouring zone's geometry, clipped to the frame. This is new scope, so it should be the owner's call.
11. **Exit label colours were lost (fixed in this step).** `.rm-mt-*` set `fill` after `.rm-f-label_*` in `tokens.css`, so the field-exit red and the residential purple never showed. `draw.label_svg` now writes the colour inline, with a test.
12. **The contract is silent on furniture and on `assemble`'s second file.** The agent wanted to add the "LOWER JEUNO" banner but could not tell whether it was allowed.
    *Fix:* in PROMPT.md, say that furniture (title banner, compass) comes from people or from defaults. Also say that `assemble`, not the agent, writes the ornament file.

## Review checklist (G12, for the owner and Spalose)

- [ ] The street, walkway and crossbars are where the art has them (side-by-side).
- [ ] No roof in the floor fill (G5).
- [ ] U8 as context, not bridge, is right.
- [ ] Shop callouts: Othon's Garments, Waag-Deeg's Magic Shop and Gems by Kshama point at the right shops.
- [ ] The ranked problems are the right ones for attempt 2, in the right order.
- [ ] G1 for 245: judged at zero shift or at the art's shift (problem 2).
- [ ] Commit `img/svg/245.svg` now, or after attempt 2.

## How to reproduce

```sh
RUN="uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml python -m tools.mapgen"
$RUN all 245          # geometry, candidates, assemble with the committed style file, check
$RUN stylecheck 245
cd build/mapgen/245 && mkdir -p report
i=0; for f in out/245.png ref/art.png ref/game.png; do i=$((i+1))
  magick $f -crop 1350x1500+450+400 +repage -resize 760x report/p$i.png; done
magick report/p1.png report/p2.png report/p3.png +append report/side-by-side.png
magick \( out/245.png -resize 900x \) \( ref/art.png -resize 900x \) \( ref/game.png -resize 900x \) +append report/full-triptych.png
magick \( out/245.png -crop 560x560+760+760 +repage \) \( ref/art.png -crop 560x560+760+760 +repage \) +append report/zoom-centre.png
cp check/overlay.png report/
```

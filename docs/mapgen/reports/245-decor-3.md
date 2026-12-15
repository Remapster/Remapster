# Lower Jeuno (245), decorator pass 3: the stairs

The first decorator pass under [SPEC section 20](../SPEC.md), 2026-12-15. The owner moved the stair markings from the cartographer to the decorator: "The cartographer can simply look for walls/edges and floors. The decorator can continue looking for details but include stairs in the search by looking at the heightmap for changes in elevation and then at the texturemap for clues about stairs (lines crooked or wavy or straight, dots failing lines, and fall back to ramp)." The stair finder (`stairs.py`, `stairs.geojson`) is gone.

**Verdict.** `decor.svg` has a new `stairs` group with 10 flights and 49 treads. `decorcheck` passed in round 2 with 0 errors and 1 warning: the drawing's stairs were removed and the owner hasn't re-checked it yet. Every pass-2 landmark, decoration and label is unchanged. `check 245` passes, and L8 now reads the decorator's flights. The owner approved both the drawing without stairs and this pass on 2026-12-15 (see below).

## How it was run

1. The stairs group (53 treads and its `<desc>`) came out of `drawing.svg` mechanically, and nothing else in the drawing changed. `cartographer.status.json` marks the approval stale and records the new blob as a pending change (commit 8d7f74b).
2. `agent-in 245 --role decorator --force` rebuilt `decor-in/` from pass 2's `decor.svg` and `labels.json`, with eight review notes `review-stairs-*` asking the agent to look at the places the old stair finder had marked. The pass-2 sandbox is kept in `build/mapgen/245/decor2/decor-in-pass2/`.
3. A fresh decorator agent (a native Claude subagent, Opus, high effort, given only `decor-in/`) followed `DECORATOR.md`. Each candidate came from the height maps and was then decided from the texture map. It used 2 decorcheck rounds and 2 previews. Its scripts are in `decor-in/scratch/`.
4. `agent-out`, `compose` (49 decor treads to `steps.gen.stairs`, 9 ramps shaded) and `check`.

The decorator needs an agent that sees only `decor-in/` (L11), which is why the pass used a subagent rather than the worker itself.

## Flights

The rise is decorcheck's fit of the height under the treads. The worst angle is the worst tread's angle off the gradient, and the limit is 15°.

| flight | treads | rise (yalm) | worst angle | stairs or ramp, and why |
|---|---|---|---|---|
| `flight.court-ne` | 5 | 5.25 | 0.4° | stairs. Straight, close, even lines across the rise between the side walls. Broad, the north stair out of the sunken court |
| `flight.court-sw` | 5 | 4.78 | 0.3° | stairs. Its twin on the south side |
| `flight.walk-ne` | 4 | 5.25 | 2.4° | stairs. Straight lines across a narrow flight up to the walkway's north-east end. Narrow and steep |
| `flight.walk-mid` | 4 | 5.25 | 2.6° | stairs. The same, by the Meadhouse |
| `flight.walk-sw` | 4 | 5.25 | 1.5° | stairs. The same, by Gems by Kshama |
| `flight.walk-merchant` | 4 | 5.25 | 1.0° | stairs. The same, by the Merchant's House |
| `flight.tower-north` | 5 | 3.79 | 0.3° | stairs. Plank lines across the whole neck. Broad and shallow, from the tower floor up to the Residential bridge |
| `flight.tenshodo-passage` | 3 | 3.26 | 0.1° | stairs. Straight lines in the back passage down to the Tenshodo landing. Short, but kept because it is the only way down |
| `flight.upper-jeuno` | 9 | 2.19 | 8.6° | stairs, partly in context. Lines across, fanning round the curve. Treads stand square to the curve, so the spacing is uneven |
| `flight.port-jeuno` | 6 | 3.82 | 5.2° | stairs, in context. Dotted lines across, stopped at the ring arch |

Candidates the agent left without treads:

| candidate | decision and why |
|---|---|
| Upper Jeuno high stairway (context) | dotted lines across, which the rule reads as stairs, but the height map is banked and rises only about 0.2 per yalm. Treads fail the angle check (82° in round 1). Left plain, compose shades it |
| Port Jeuno past the ring arch (context) | the same: dotted lines, but a fall of about 0.15. One tread failed at 60°, another under the arch at 48°. Left plain |
| Tenshodo hall stairs | a real flight with straight lines across, but pass 2 already drew it as the decoration `stairs.tenshodo`, which explains a floor piece. It stays there (open question below) |
| Square-to-tower passage | a ramp: nothing across, and under 1 yalm |
| Meadhouse dais, Tenshodo walkway | ramps: nothing across |
| Under the Merchant's walk | a ramp, already hatched in pass 2 as `ramp.under-walk` |
| Rolanberry gatehouse platforms | edges: the plank lines run along them, not across |
| Fountain plinth, beds, hedge, counters, gutters, small room rises | not stairs: furniture, kerbs and water, mostly drawn already |
| Residential bridge (context) | flat along its length |

The flat-floor count for `flight.upper-jeuno` (2 treads) comes from the level height map, which doesn't reach far past the zone line. The agent measures 5 yalm there in the upper layer. It is a note in the table, not an error.

## Checks

| check | result |
|---|---|
| `decorcheck 245` | 0 errors, 1 warning (the floorplan is pending re-check). My rerun after `agent-out` gives the same |
| `check 245` | passed. L8 "10 flights, 49 treads" passes. The decorator row passes: 39 elements, 10 labels, 32/32 pieces explained. L1, L7, L9 (10/18) and L12 miss as in pass 2. L11 misses because the cartographer's old `agent-in` has `preview/map.png` without `preview.log`, which predates this pass |
| `notes 245` | clean, and it lists both pending changes |
| tests | 269 pass (the stair finder's tests are gone), pyflakes clean |
| `regress` | passes on 151_1, 230, 235, 100 and 245, numbers as before, and it changed no tracked file |

## Review sheet

`drawsheet 245 decor3 --against build/mapgen/245/decor2/map.png`. Each image sets decor 3 beside the texture map, the height map (new in `drawsheet`: each layer in grey, stretched over the crop), the pass-2 map with the cartographer's old stairs, and the game map. The images stay in `build/` and are not committed.

| image | what |
|---|---|
| `build/mapgen/245/decor3/full.png`, `street.png` | the whole map and the street |
| `build/mapgen/245/decor3/spot-stairs-court-north.png`, `-court-south.png` | the sunken court's two flights |
| `build/mapgen/245/decor3/spot-stairs-walk-ne.png`, `-walk-merchant.png` | the narrow flights up to the walkway |
| `build/mapgen/245/decor3/spot-stairs-tower.png` | the tower steps and the start of Upper Jeuno |
| `build/mapgen/245/decor3/spot-stairs-upper-jeuno-high.png`, `-port-jeuno.png` | the long context stairways, treaded part and plain part |
| `build/mapgen/245/decor3/spot-stairs-tenshodo.png` | the passage flight and the hall stairs left as a decoration |
| `build/mapgen/245/decor3/agent-notes.md`, `decorcheck.md` | the agent's notes and its decorcheck |

I looked at the court, tower and Port Jeuno sheets by eye. The treads sit where the texture shows lines across, and the shading runs the right way.

## The owner's answers

Akaden approved the drawing without stairs (commit 8d7f74b) and this pass (commit 9620553) on 2026-12-15. Both approvals are in the status files with their blobs, and the stale mark and the pending changes are cleared. His answers to the open questions are recorded as decisions in `decorator.status.json`:

- **Tenshodo hall stairs.** They stay the decoration `stairs.tenshodo`, "perfect as-is". They don't move into the `stairs` group.
- **Long context stairways.** Shading is enough for the shallow stretches to Upper and Port Jeuno. They stay without treads, and the 15° limit stays as it is in context too.
- **Upper Jeuno spacing.** The curved treads stay uneven by up to 1.3 units so that each one stays square to the slope. The owner raised nothing here.

## How to reproduce

From the repo root, with `R=(uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen)`:

```
"${R[@]}" notes 245 && "${R[@]}" brief 245 && "${R[@]}" agent-in 245 --role decorator --force
# a fresh agent follows build/mapgen/245/decor-in/DECORATOR.md, starting from pass 2 and the review-stairs-* notes
"${R[@]}" agent-out 245 --role decorator && "${R[@]}" compose 245 && "${R[@]}" check 245
"${R[@]}" drawsheet 245 decor3 --against build/mapgen/245/decor2/map.png
```

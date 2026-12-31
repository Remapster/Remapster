# Report: 40/0, Dynamis - Buburimu, r0

The map is an alternate of 118/0. This round carries out two new remarks, at F-6 and K-6. Nothing else in the drawing changed.

| remark | what I did |
|---|---|
| f6-tunnel-shut, gone-exit-f6 | Took out the whole tunnel, floor and dashed sides. The cliff now closes its mouth with a natural wall from (755,741) to (770,736), and the floor ends along it. The loose rock stays in front. |
| k6-cave-shut | Took out the covered way, floor and dashed sides. The cliff now runs on from (1378,816) round the small corner to the coast line at (1391,807). The beach before it stays floor. |
| gone-exit-d7 | Unchanged: closed at the new rocks, at about (559,853). |
| gone-exit-i9 | Unchanged: closed along the plank fence, at y 1104. |

At both places `stops.geojson` has an unseen wall across the mouth, as the remarks say.

At F-6 the middle of the line lies 1 px north of the points in the remark, at (759,737) and (764,736), so that it does not touch the loose rock.

## Unsure

- F-6: the data has some walkable ground up to about 8 px north of the new line, among rough rock before the unseen wall. The line follows the remark and leaves it out.
- I-9, from the last run: the fence is not in the table of differences, and the marker `dynamis_threshold` at (1142,1110) lies about 6 px behind the wall. It is set by hand and not exact. If players arrive south of the fence, the closing is wrong; an editor who knows the event can settle it.

## Checks

I looked at the composed map whole, and at F-6 and K-6 enlarged. `svgq finish` finds no loose end and no cut-off floor that the original does not have too. It lists 16 short drops beside walked floor with no line, the tallest 1.3 yalm. One, 1.1 yalm high and 1.7 yalm long, is at F-6 (761,741), in the rough ground at the foot of the cliff; it is too short to draw. I did not work through the others, as the drawing outside the table is approved.

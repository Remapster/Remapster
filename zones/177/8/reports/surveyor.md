# Surveyor's report, 177/8 Ve'Lugannon Palace, rounds r0 to r2

## The cover does not pass

`halls | 4408.4 | 44.1 | 0.6777 | 0.0142 | 0.3080 | 0.0000 | 277.2`

(columns: trim, target, bare, visible, hidden, empty, outside, unreached)

About 31% of the target cannot show in any trim: the middle of the four big halls, about 335 square map units each. Players stand on that floor, and the game map draws it, but the data has no drawn surface there, in this map or in the whole zone; only the hall's ceiling lies over it. The cover counts such floor as "bare" and leaves it out only where nothing at all lies over it, and here the ceiling does. With the ceiling kept it would count as hidden, with it removed it counts as empty.

I did not mark these halls `notfloor`: it is real floor, and that would only hide the gap from the count. Of the target floor that can show, the trim shows 97.9% (0.6777 of 0.6919); the rest is mostly under the overhanging walls of the ramp.

### Round r1: the same failure, checked again

`trim.json` is unchanged: no operation can show floor that has no surface. On scratch copies I left the four hall floors out of the count, to see what the rest does:

| `above` | trim | whole floor | passes |
|---|---|---|---|
| 2.5 (as it is) | 0.978 | 0.967 | no |
| 2 | 0.989 | 0.978 | no |
| 1.8 | 0.992 | 0.981 | yes |

So my r0 line that leaving the halls out would bring the share to about 98% was too good: the whole floor would reach 96.7%.

Round r2 brought the same failure with no new input or feedback. The cover gives the same figures, and nothing was changed.

**To decide, for the coordinator or the editors:** either accept this cover as it is, or excuse the four hall floors by a remark or in the cover tool (it could count floor under a ceiling alone, with no surface of its own, as bare). If they are excused and the gate must pass, set `above` to 1.8. The price is worse wall lines: at 2 and 2.3 the preview had stray triangles and gaps on the ramp. I did not preview 1.8.

## The trim

One trim, `halls`: no floor people walk on lies over other floor.

- `cut` 2.5 yalm over the floor: ceilings, vaults, door heads and overhanging upper walls. I previewed wall lines at 1.5, 2, 2.3, 2.5 and 3 yalm. Below 2.5 lines go missing on the ramp and round the central chamber, and stray triangles appear; 3 hides twice as much floor (3.0% of the target against 1.4%).
- `notfloor` for tops of door frames, wall mouldings and wall bulges south of the ramp, 3 to 7 yalm over the floor. It takes about 346 square map units out of the count, most of it steep wall the data lists as floor.

## Feedback and findings

None on this map.

## Unsure

- Whether the game shows the hall floors with an effect the data here does not hold. I only know that no mesh is there.
- The notfloor band goes by height, from 3 yalm over the floor. I checked it at a few points and in the cover picture, not at every ledge.
- The wall lines are weak round the halls and on the inner side of the ramp's eastern leg. handoff.json says what to use instead.

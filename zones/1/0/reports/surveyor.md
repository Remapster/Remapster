# Phanauet Channel, map 1/0: surveyor, round r0

## Trims

One trim, `deck`. The map is a single ship with one level of floor, 2.05 to 4.45 yalm.

- `cut` above 3 yalm over the floor: takes away the cabin roof and what stands on it. The roof hid the walkway round the cabin.
- `keep` for the paddle wheel, its frames and the wall behind the cabin: the cut had taken pieces of the frames. They hide no floor people walk on.

Cover: 100% of the target and of all reached floor. Without operations it was 96.9% and failed.

## Floor no picture shows

- Roof of the cabin, 7.6 yalm and higher: nobody reaches it.
- Strip at (1328, 1085) px, 4.5 yalm, called reached: no surface is drawn at that height, only the deck at 2.0 below. Probably the top of an unseen barrier.
- Low floor under the wheel's frames and the stern wall, 2.1 yalm: nobody reaches it.

## Remarks and findings

None were open.

## Unsure

- The sandbox had no earlier `trim.json`, `history.json` or feedback, though the ticket speaks of a last run. This trim is made new. I could not see `zones/1/0/settings.json` or what changed in it, and changed nothing there.
- The data ends the reached floor on the walkway east of the cabin at y 297 (map units), while the planks go on. I found no cause.
- No game map exists, so what to stress is a judgement from the 3D shapes alone.

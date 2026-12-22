# Port Windurst (240, map 1): survey, round 1

## Layers
- `street`: ground floor, quays, piers and all seven rooms. Cut 3 yalms over the floor; the four shop ships are cut at 6.6 so that their decks and shops show.
- `terraces`: the terrace round the Orastery's tower and the air travel agency's roof terrace. Both are reached by outside stairs and lie over rooms, so they need a layer of their own.

Cover: street 99.7%, terraces 99.97%, all floor 99.65%. It passes.

## Not counted as floor
- The Fishermen's Guild ship's roof, chimney and mast. The other three ships have the same roofs, and the data say nobody reaches those.
- The roof of the warehouse at Fishmonger Landing: a flat lid at 20.5 yalms with no way up.
- Palm fronds.

## Kept for the game's map
The headlands, the north-east shore, the south-east cape, the lighthouse and the upper river bridge. They hide no walkable floor.

## Notes and findings
None this round.

## Unsure of
- The western cliff top (about 10,400 square yalms) counts as reached in the data. I found no way up, but did not prove there is none, so it stays in the count. It is much of the street layer's target. If it is not floor, it should be marked so.
- The wall tracer ignores `keep`. A new trace with a changed cut gave the same lines round the kept land. The pictures and the cover do honour it. `handoff.json` lists the stray lines; the tool itself needs a look.
- Rooms 412, 413 and 416 are under 95%, hidden by their own counters and roof edges.

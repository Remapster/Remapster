# Pso'Xja, map 9/15: trim notes

## This run
The ticket asks to bring the drawing to today's style guide. Both trims were checked against it and `trim.json` is unchanged: every floor shows, and no change was needed for the new rules. Walls, floors, exits, pits and labels are drawn by later roles; the handoff now tells them what the guide needs to know here.

## Trims
- `hall`: the platforms at -48, the small rooms and all corridors, as on the game map, plus the stair corridor in the west. Ceilings are cut 3 yalms over the floor; the hall ceiling and the arch rings of the lift shafts are dropped.
- `pit`: the floor at -64 under the platforms, and the stair corridor where the upper west corridor covers it. A trim of its own, since the platforms lie over it.

Not counted as floor: arch rings, wall ledges and mouldings, ceiling beams and column tops.

## Cover
hall 99.4%, pit 99.8%, all floor 99.3%. Passed. "Floor no picture shows": none.

## Wall lines
Six tracing settings were tried on both trims, none saved.
- `city_deepest_line_yalm` 20 brings the hall's outer walls into `hall`, but also piers from under the platforms. `pit` has those walls already.
- `city_shortest_line_yalm` 2 adds 23 lines in `hall` and 20 in `pit`, nearly all under 8 yalms.
- `waist_yalm` 0.5 adds 39 px in `hall` and nothing in `pit`. `shortest_line_yalm` 4, `cliff_drop_yalm` 0.5 and `reach_yalm` 4 change no line count or length.

## Handoff
New: `hall-walls`, `laid-floor`, `corridor-door`, `side-stairs`. Made clearer: `pit-floor`, `stair-corridor`, `corridor-cuts`, `lift-shafts`.

## Findings and remarks
None open.

## Unsure
- Whether players can get into the pit. The data says walkable; no way down was found. It is kept as floor.
- Where the stair corridor leads: its floor ends at (176, 240) with nothing beyond in the zone.
- Whether the walk along the hall's south wall should stay whole on this map, as its data is that of map 9/14.
- A thin collar of vault is left at (208, 248) in `hall`. It hides very little floor.
- The wall lines stay sparse along the stair corridor and parts of the side stairs.

# Pso'Xja 9/7: survey, r0 of the regeneration run

`trim.json` is unchanged. I checked it again against the style guide of today, and it holds: one trim, `halls`, shows the whole map. What the new style asks for is drawn by the later roles; for them I brought the handoff up to date.

- The map is one storey: rooms, corridors and the round lift hall at -32, with a corridor in the north-west that climbs to -16. No floor that people walk on lies over another.
- A cut 3 yalms over the floor takes away all ceilings and the lift's stone frame.
- Five `notfloor` boxes take out things that only look like floor to the data: beams under the round hall, the rings and pillar ledges of the lift's frame, and the tops of mouldings and walls.
- Cover: 99.7%, passed. What is hidden is mostly the floor inside the solid dais in the north-east room.
- "Floor no picture shows" lists two places. Both are marked as not floor: the beams under the round hall, and the moulding along the walls of the east corridor. The game map draws neither.
- Wall lines: defaults. The preview still lacks the side walls of the stairs and still has the beams round the lift; both are in the handoff.
- Feedback and findings: none.

## Changed in the handoff

- `lift-shaft`: the hole is where the lift runs, not a pit; the guide wants a plain platform with the label "Elevator" (E-10). Sizes of hole and kerb added.
- `stairs-without-walls`, `corridor-goes-on`, `dais`: what the guide's rules on stairs, passages and small raises mean here.
- `chambers-not-rooms`: new. The game keeps no room apart here, so the chambers are floor with walls.
- Positions are now written so that the brief converts them correctly; two were wrong there.

## Unsure

- That nobody can walk on the ledges under the round hall (-40 to -36) is judged from the 3D views and mesh names, not from the game.
- Most "ways to the other maps" in the brief look false, judged by their heights; I did not check each one.
- The lift's platform is not in the data I have, so its true size is not known; the hole's edge is the best measure.
- The game map has no measured shift against the data. By eye its shapes agree with the floor.

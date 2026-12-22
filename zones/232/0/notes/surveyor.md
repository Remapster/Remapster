# Port San d'Oria, 232/0, round 1

## Layers
- `street`: the whole port with the gallery at 14 yalms. Roofs more than 3 yalms over the floor are cut.
- `cargo-rooms`: the same, without the gallery that lies over the north halves of Cargo Rooms A and B, so the rooms and their north doors show whole.

In both, the plain dark dummy boxes `wear_inbox` (0:26, 0:27) in the cargo rooms are dropped, and the docked airship is left out.

## Notes and findings
None this round.

## Unsure
- The airship is counted as scenery, with its cabin sa369, a listed room (171 square yalms). The deck has collision but no geometry, and the game's map draws neither. If the cabin should be on the map, remove the `scenery` op and the last `drop` of each layer; the deck still cannot show.
- That the deck and cabin are a docked airship is read from the data (deck collision with no geometry, a furnished cabin past the pier's end), not from a picture of the ship.
- The wall preview has lines along the edges of the water planes in the dock and on the far harbour walls; the handoff says they are no walls.

# City guide

Adds to `common.md`, which says how to read the ids and marks.

## Walls and floor

- **W-02** Most walls are built. Natural edges, such as a harbour's rocks or a cliff behind the houses, stay uneven.
- **W-09** A street wall is one long line fitted to its edge. At least half of the wall length runs straight for 8 yalms or more. (Spalose, 2026-12-23)
  - Example: a street with twelve house fronts, each set back a little differently, has one straight line down each side.
  - Check: do most street walls run on for 8 yalms or more without a bend?

## Rooms

- **R-02** Shops, guilds, inns and houses are rooms. Halls people walk through, such as those of an airship terminal, are street. (Spalose, 2026-12-23)
  - Example: an inn is a room. The terminal hall you cross to reach the airship is street.

## Exits

- **E-06** An exit to a World or Dungeon zone has a red label. An exit to another City has a dark, larger one.
  - Example: from a city, the name of the field outside the gate is red, and the name of the next city is dark.
  - Red: `#9c4c36`, 42 px. Dark: `rm-t-exit_city` (`#6e4523`, 48 px).
- **E-07** Nothing is drawn past the exit to the Residential Area. (Akaden, 2026-12-18) It has that name, in blue, `#5d5477`.

## Water and ships

- **S-03** Water in a city has the lighter wash. *Waiting for the talk about water.*
  - `rm-f-water_city` (`#8f8c62`, 35 %).
- **L-10** A ship or airship at its quay is a landmark, drawn if the game map draws it. (Spalose, 2026-12-23)
  - It is drawn on the water, without floor colour (F-05).

## Labels

- **N-04** Buildings, shops, streets and squares have the names the game map prints. Names that do not fit inside stand beside the town in tidy columns, each with a leader. (Spalose, 2026-12-23)
  - Example: in a crowded market the shop names stand in one straight column beside the town, each with its line.
  - Check: is every name of the game map there, and every column straight?

## Shading

- **H-02** Each area between walls has one flat tone, one of five shades from dark (low) to light (high). A long ramp goes from shade to shade along its length. Slopes are not lit from one side, as hills in the open are. (Spalose, 2026-12-23)
  - mapgen colours each area of floor by its height. Example: a plaza at street level is plain, a terrace above it a shade lighter, and a sunken canal walk a shade darker.
  - Not lit from one side: a ramp has no bright and no dark flank.
  - Check: is each area one even shade, with higher areas lighter and lower ones darker?

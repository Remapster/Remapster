# Survey of 160/4, Den of Rancor, round r0

## Trims

One trim, `cave`. The map is a single storey: a chamber, a tunnel falling from -6 to -26, and a crossing with passages. No walkable floor lies over other floor; everything listed as level 1 is the top of an ornament.

- `cut` 3 yalms over the floor: the ceiling, which is one mesh with the walls.
- `drop` of two cloths on beams at the tunnel mouths, and of the beams and rocks over the gate.
- `notfloor` for the tops of the eight stone pillars, the cloths, and the rocks over the gate. Seen in the 3D view: nobody stands there.

Cover: 99.2% of the target and 99.1% of all reached floor. Passed. "Floor no picture shows" is empty.

The wall lines keep the default settings: `reach_yalm` 3, `shortest_line_yalm` 4 and `waist_yalm` 0.6 changed little. Some tunnel sides and the chamber's ledges have no line; see `missing-wall-lines` and `chamber-ledges` in the handoff.

## Remarks and findings

None in this round.

## Unsure

- `dark-patch`: flagged as water nobody reaches, but gravel in the 3D view and plain ground on the game map.
- `gate-north`: the game map leaves out the gate and the way behind it. The data has floor there, so the trim shows it.
- The game map has no measured shift against the data.

# Review r0 for regeneration ticket #1842, map 76/1 (Silver Sea Remnants)

All 23 cells looked at. The remark ticket-2026-12-31 is followed. One new finding, low, for compose. None open for a role.

## The doorways

- I measured every doorway in `drawing.svg`: 42, each 8 px from the middle of one side's line to the middle of the other's, 4 px to each side of the doorway's middle, and 6 px deep. The one at (1024, 800) in H-6 has its sides on x 1020 and 1028.
- The four between two chambers side by side are among them: (800, 1024), (864, 1024), (1184, 1024) and (1248, 1024).
- At each, the ends of the walls lie on the sides, and the edge of the floor runs along the walls everywhere on the map, with no piece left over.
- Over the texture I looked closely at nine of them, round the north chamber, the middle west chambers and the south-west chamber: the sides fit the door frames.
- About 5 px of floor show between the lines. At the whole map's size the openings are small, but still read as open.
- `gone.md`: nothing is gone.

## Routes

The map has no exit that is drawn, so the walk starts at the entrance corridor in the north.

- Entrance corridor to the north chamber: H-6, H-7. Clear; the corridor ends at a closed door in the game.
- North chamber by the west side to the south chamber: H-7, G-7, G-8, F-8, F-9, F-10, G-10, H-10. Clear; each doorway on the way reads as open.
- North chamber by the east side to the south chamber: H-7, I-7, I-8, J-8, J-9, J-10, I-10, H-10. Clear, as in the west.
- South chamber to the central hall and the teleporter platform: H-10, H-9, H-8. Clear.
- Middle west chamber to its side chambers and dead ends: G-8 to F-8 and F-7/G-7, G-8 to G-9. Clear; the dead ends are closed at sealed doors.
- Middle east chamber to its side chambers and dead ends: J-8 to J-7/I-7, J-8 to I-8 and I-9. Clear, as in the west.
- The three crosses in F-9/G-10, H-10 and J-9/I-10: screens people walk round. The height map does not show the two at the sides, so I looked at both in 3D: tall screens between columns, as drawn. Their square ends are the finding for compose.

## What the checks flag, and why it is fine

- lint, 12 loose ends: the free ends of the three screen crosses.
- drops, 62 places of up to 15 yalms, all a few yalms inside a drawn wall: tops of columns along the walls, by the height map at zoom 2 and the surveyor's notes. I did not crop each one.
- reach: one island, as the map has no exit. No way is cut off.
- doors, labels, leaders, decor-check: nothing flagged.

## Unsure, for the editors

- **A name for Alzadaal Undersea Ruins at (1024, 752), H-6?** The brief's list of exits has it there, set by hand, and the marker `assault_seal` stands at the same spot, but `exits.json` has no exit and the corridor ends at a closed door. If people can leave there, E-04 and N-02 ask for a name; if they only arrive, N-02 gives none. The data does not say which, so I raised nothing. Carried over from the last run.
- **Height tone.** The floor climbs from -16 to 0 yalm in five levels, all in the same tone. H-01 lets a map with little height hardly change colour, so this is no finding, but the flights do not show which way they climb. Carried over from the last run.
- **The other maps of the zone.** This folder holds 76/1 only, so I could not compare the doorways with those of 76/2 to 76/5.

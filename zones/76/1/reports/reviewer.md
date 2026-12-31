# Review r0 for regeneration ticket #816, map 76/1 (Silver Sea Remnants)

All 23 cells looked at. The remark platform-stencil is followed. No new findings, none open.

## The new platform

It is the stencil `teleporter-aht-urhgan`, upright, 20 px square, its middle at (1024, 960) in H-8. The old `platform` and `platform-disc` shapes are gone. Over the texture it fits: the disc and the four posts lie on those of the game. The short step on the south side is not drawn, as the stencil has none. `gone.md` lists only the old drawing.

## Routes

The map has no exit that is drawn, so the walk starts at the entrance corridor in the north.

- Entrance corridor to the north chamber: H-6, H-7. Clear; the corridor ends at a closed door in the game.
- North chamber by the west side to the south chamber: H-7, G-7, G-8, F-8, F-9, F-10, G-10, H-10. Clear.
- North chamber by the east side to the south chamber: H-7, I-7, I-8, J-8, J-9, J-10, I-10, H-10. Clear.
- South chamber to the central hall and the teleporter platform: H-10, H-9, H-8. Clear; the platform reads as a thing of its own, not as a wall.
- Middle west chamber to its three side chambers: G-8 to F-8 and F-7/G-7, G-8 to G-9. Clear; the dead ends are closed at sealed doors.
- Middle east chamber to its three side chambers: J-8 to J-7/I-7, J-8 to I-8 and I-9. Clear, as in the west.
- The three crosses in F-9/G-10, H-10 and J-9/I-10: screens people walk round. The height map shows the one in H-10; the other two rest on the surveyor's handoff and the review of 2026-12-28.

## What the checks flag, and why it is fine

- lint, 12 loose ends: the free ends of the three screen crosses.
- drops, 62 places of up to 15 yalms: I laid the heights over the central hall and the two large southern halls, where the tallest are. They are the tops of columns that stand against the walls, 2 to 5 yalms inside the wall line, not ledges.
- reach: one island, as the map has no exit. No way is cut off.
- doors, labels, leaders, decor-check: nothing flagged.

## Unsure, for the editors

- **A name for Alzadaal Undersea Ruins at (1024, 752), H-6?** The brief's list of exits has it there, set by hand, and the marker `assault_seal` stands at the same spot. `exits.json` has no exit, and in 3D the corridor ends at a closed double door. If people can leave there, E-04 and N-02 ask for a name; if they only arrive, N-02 gives none, and the proposed part of E-13 draws no line for a battlefield's way in or out. The data does not say which it is, so I raised nothing. The answer probably holds for the other Remnants too.
- **Height tone.** The floor climbs from -16 to 0 yalm in five levels, all in the same tone. H-01 lets a map with little height hardly change colour, so this is no finding, but the flights do not show which way they climb. Carried over from the last run.
- **The other maps of the zone.** This folder holds 76/1 only. Whether their platforms look the same was not checked.

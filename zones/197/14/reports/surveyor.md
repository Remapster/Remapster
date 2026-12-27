# Surveyor's report, map 197/14 (Crawlers' Nest), r0

The map is one short way: a natural tunnel from map 197/17, a door, a small hall and a round chamber with a machine in the middle. All its floor lies on one level, so there is one trim.

## The trim: `chamber`

- `cut`, 2 yalms over the floor: takes off the roofs of tunnel, hall and chamber. I also tried 3, 2.5 and 1.5. At 3 the cover fails, because the walls lean in over the floor. At 2 the wall lines follow the most of the chamber.
- `notfloor`, everything over 3.3 yalms in the hall and the chamber: shelves and bulges in the walls and vault that nobody can get to.
- `notfloor`, the machine ("dupricater" in the data). The floor under and round it still counts.

The cover passes: 99.9% of the trim's target and 99.7% of the whole floor. "Floor no picture shows" lists nothing.

The settings of the wall lines are the defaults. Shorter lines, a lower waist, a longer reach and less smoothing gave no better chamber outline.

## Remarks and findings

None on this map in this round.

## Unsure of

- The chamber's outline has gaps in the wall lines to the north and south. The cartographer has to close it by the foot of the wall (handoff `chamber-outline`).
- A narrow strip behind the chamber wall counts as floor in the data, and shows in the picture. I left it in and told the cartographer (handoff `strip-behind-wall`).
- Whether the machine should be drawn. The game map leaves it out, but it fills the middle of the chamber and people walk round it.

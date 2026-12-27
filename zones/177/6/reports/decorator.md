# Decorator, map 177/6, round r1

## Findings
- **F001, stair lines crowd at the inner bends: fixed.** 38 lines, drawn anew on the walls the cartographer moved. At the inner wall they are 3.8 to 4.7 px apart, in the middle of the flight 4.0 to 6.4 px. compose adds a line half way where the middle gap passes about 6.5 px, so the fan is spread over the whole U instead of the corners only.

## The new floorplan
- The map is now drawn as built (F003, the cartographer's). Only the stairs touch what changed, and all of them end on the new walls.

## Not drawn, and why
- Water, landmarks, gold buildings, woods: the game map shows none here.
- Labels: the game map prints only its title. There is no exit, and a passage gets no name (E-04). `labels.json` is empty.
- Pillars in the three round halls, roots and loose stones: small, and not on the game map (W-08, L-09).

## Unsure
- The lines on the straight sides of the U slant a little, though the real treads there run straight across. That is the price for the even gaps.
- The pillars in the middle of the halls could help a player tell the halls apart. I followed the game map and left them out.

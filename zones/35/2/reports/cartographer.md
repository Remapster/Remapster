# The Garden of Ru'Hmet, map 35/2: cartographer, regeneration run, round r0

## Feedback
- **light-shafts-not-brown, done:** `data-pit` is off wall-9, wall-18, wall-27, wall-36, wall-45 and wall-148. The lines are as they were, and there is no floor inside, so the colour of the land shows in them. The two long shafts, wall-146 and wall-147, stay brown.

## The new compose (#282)
- I composed the map again and looked at the main building and all five towers. Nothing in the drawing had to change for it.
- The free ends of the ledges in the three split halls now taper to a point. I checked the middle hall against the height map: the lines stand on the drops and the ramps are open. The other two have the same shape.

Nothing else in the drawing was changed.

## Moved or left out on purpose, from the last run
- The map repeats a few kinds of room; each was measured once and set at its places. The lines carry no traced ids.
- The five towers are floor with walls and not rooms, as the surveyor advised and the game map shows.
- The gallery side rooms share one line with their neighbours; the data has two walls 2 to 3 px apart.
- Left out: small niches, false doors, wall fittings, the four columns of the middle hall.
- The ramp lines in the ten hexagons stop about 5 px short, as compose would join longer ones to the walls and shut the floor beside the ramp.

## Checks
- `reach`: only the five towers are islands, which is meant. `doors`: all 11 are open.
- `lint`: 28 free ends of ledges beside ramps, which are meant, and eight 2 px pieces of wall at the bridge ends.
- `drops`: 22 places beside walked floor have no line, the tallest 1.8 yalms. 20 are the gaps at the foot of the hexagon ramps, left open on purpose (see above). The other two, at (1024, 839) and (1024, 1337), are in the end rooms north and south. The north one is the side of a small raised thing, about 1.5 yalms deep and 1.8 high, too small for a line; I take the south one to be the same, by symmetry.

## Unsure
- **Central light shaft (H-8).** Its platform and ramp are floor inside an unfilled opening. The two colours are close, so only the line tells them apart.
- **Hexagons at the ends of the towers.** The ring platform stands about 4.5 yalms over the lowest floor round it. Its edge has no ledge, only the sides of the ramp have.
- **The two long shafts.** They stay pits, as the remark says. I did not look into them again.

# Tahrongi Canyon, 117/0, round r0

There were no remarks and no findings.

## What I drew
- One floor for the canyon and its passes. Its edge is the foot of the cliffs, taken from the walkable data, smoothed and simplified. The walls run along the same points and keep the ids of the traced lines they follow; short traced lines are joined into longer ones.
- The way past the exits to Meriphataud Mountains, East Sarutabaruta and Buburimu Peninsula, about as far as the game map draws it.
- The covered way to the Maze of Shakrami, and the blind one in the west.
- The banks of the sunken channel that the game map shows as a light road (surveyor's note road-lines: I checked the heights, and they are real drops).

## Moved or left out on purpose
- The narrowest places of the passes are widened from 4 to 5 px to about 11 px.
- The banks of the channel are moved about 2 px outward.
- The Crag of Mea has no wall round its foot: plain floor lies under it for the landmark.
- Traced lines on the cliff tops, on the far cliffs and round the posts of the Crag are left out.
- Some 200 low rock steps on the plain, 2 to 4 yalm high, are left out, though the style guide gives every drop over about 1 yalm a line. The game map shows none of them.

## Not sure
- Whether the editors want those low rock steps drawn.
- Whether the foot of the Crag should have a wall as well as the landmark.
- The channel piece at (868-914, 686-732) is closed all round. The walkable data counts it as reached, so there may be a way out that I did not find.

## Checks
- `reach`: all 4 exits reachable, no island.
- `lint`: 12 loose ends, all where the channel's banks run out.
- `drops`: still lists many drops with no line. The ones I looked at were trees, the Crag and its posts, parts of the cliff faces and the low rock steps. I did not go through the whole list.

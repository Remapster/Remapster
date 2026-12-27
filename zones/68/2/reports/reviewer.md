# Review r0 of 68/2, Aydeewa Subterrane, second look

The cartographer drew the ten pillars (F003) and the foot of the two raised banks (F004); both are fixed. The decorator turned the arrow at the round chamber so that it keeps clear of the new pillars. There is nothing new, and nothing left for the surveyor, cartographer or decorator. F001 (one height tone) and F002 (the light border of the red arrows over wall lines) stay open for compose.

In my first look I had called it fine to leave the pillars out, because the game map draws none. That was wrong: they are over the size limit of W-08.

## What I am unsure of

- **The opening at (1433, 987)**, between the north-east chamber and the round chamber. The bank there goes from -39.2 down to about -41 yalm, and its steepest step is 1.2 to 1.5 yalm, only just over the 1 yalm people climb. The game map draws rock between the two chambers. Only a try in the game can tell whether people drop down there, or can also walk up.
- **The other five ledges across the tunnels.** The cartographer's handoffs still say the game map does not draw them. It does: it shows a closed line in the same places, which speaks for the ledges. Their steepest step is 1.0 to 1.3 yalm, about 3 yalm in all.
- **The second step on the two banks**, about 10 px from the inner corner, rises about 1.5 yalm and has no line. I accept that: a second line so close would crowd the corner. By the letter of W-05 it could have one.
- **The size of the red arrows.** Their heads are wider than the tunnels, and two nearly touch at (1183, 930). The rules fix the size, so a smaller arrow for caves would be for the editors to decide.

## Looked at and left

- `svgq.py lint` names two loose ends, ledge-6 at (1259, 1138) and ledge-7 at (1363, 911). Both are meant: the bank runs out there.
- `measure.py drops` still lists 25 drops beside walked floor with no line. By their places they are thin posts, roots, rock at the walls and the shelves in the small caves. I did not measure each one.

# Beaucedine Glacier [S], map 136/0, round r0 of the regeneration run

There was one finding. Both remarks were done in earlier runs and still hold.
- F009: the three hollows wall-1, wall-2 and wall-3 have no pit mark any more, as the floor data has deep water in them (W-12). The lines are the same. At wall-1 and wall-2 the edge of floor-1 was up to about 1 px beside the line and now lies on it. Until the decorator fills them as ponds they show bare paper.
- The ticket, R-03: I looked at both gates in mg view. At _3s1 (911, 832) and at _3s0 (1104, 1344) a black iron gate stands shut across the way, between two posts that reach to the cliffs. Walls and floor already go on through both, so the drawing needs no change. The two thin lines are the decorator's, and the handoffs gate-north and gate-south give the place and width.
- north-east-terrace-no-floor: the high terrace in J-7 is bare paper, with every line round it.
- tower-rings-out: nothing of the plan of the six towers is drawn.

Nothing else in the drawing changed.

## Done in earlier runs
- The land is terraces about 20 yalms apart. Every cliff between them is one simplified line from the height map, and the floor ends exactly on it.
- Five ramps are open between their two side lines.
- Three small shafts are marked as holes people can drop through.
- The way to Xarcabard [S] runs as far as the data and the game map have it. The tunnel to Batallia Downs [S] is a covered way.
- Cliffs beyond the walked floor have paler lines.

## On purpose
- The data has a room and stairs under each tower, with drops of about 11 yalms. `svgq finish` lists them as drops with no line; they stay out (tower-rings-out).
- Lines of my own replace the traced ones, which were broken at many places. `diff --traced` therefore lists many traced ids as dropped.
- The way ends at a steep bank at (1267, 850) and (814, 1331), though the game map shows both going on.
- High ledges that nobody reaches have no floor: (864, 865), (881, 1289), (1082, 825) (F004) and (886, 1252) to (951, 1276) (F008).
- The hole at (979, 1231) stands 2 to 3 px off its true place and is smaller than the other two, to stay clear of both cliff lines (F007).
- Snow drifts, boulders, black structures and gate posts have no lines.

## Unsure
- Whether a player opens the two gates by examining them, or needs something for it. The pictures do not say; it decides whether the space between the lines stays plain.
- `svgq finish` still lists 30 loose ends and 142 drops with no line. I changed none of those lines and did not go through the lists again in this run.
- The coast north of y 856 and south of y 1312 is from the game map only.
- Whether the snow drifts need ledges. They are up to about 5 yalms high and at most about 13 yalms long, and people walk round them. The game map draws none. I read the whole list of drops, but looked at the pictures only for the eastern snowfield (1175, 920) to (1335, 1200).

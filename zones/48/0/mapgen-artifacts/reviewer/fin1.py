import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Al Zahbi reads well and the fixes hold: the drawbridges show the floor running through, the gate towers stand as on the game map, the ways past the gates fade towards their arrows and the unreachable hall steps back. No new fault was found. Only the shadow in the Hall of Binding is still on the wrong level, which is for compose."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F010","status":"fixed","why":"both drawbridges have only their thin outline; the floor's own colour runs through them"},
{"id":"F011","status":"fixed","why":"the hall's walls are at half strength, the entry rooms and the walkway at full; the lines join at 1457,672 and 1457,736"},
{"id":"F012","status":"open","why":"still so: the walkway darkens from about x 1470 to 1520, up to about 9 of 255 levels, and the hall's floor below it on both sides has no shadow; compose has made no change here"},
{"id":"F013","status":"fixed","why":"all three ways run straight for about 37 to 40 px and fade out towards their arrows; the side legs are gone"},
{"id":"F014","status":"fixed","why":"all six towers are closed boxes with paper inside, across the wall as on the game map; the gates between them are open. That decor-check lists them on the wall is meant"},
{"id":"F015","status":"fixed","why":"the label starts at x 1544, about 38 px clear of Galeserpent Square, and lies on bare paper nearer to the gate"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, Al Zahbi (48/0)

Five of the six findings are fixed (F010, F011, F013, F014, F015). Nothing new was found.

## Open
- F012 (low, compose): the shadow in the Hall of Binding lies on the walkway instead of on the hall's floor below it.

## Checks
- reach: one island, the lower floor of the hall, which nobody reaches. It is drawn lighter now.
- lint, doors, drops, leaders: the same spots as in r0, looked at then and right as drawn.
- decor-check: lists the six gate towers because they lie on the wall. That is meant.

## Unsure of
- Why compose puts the hall's shadow on the walkway. One floor piece, floor-27, for both levels is a guess.
- The ways past the three gates leave out a bend that the data has. The game map draws no way there; an editor may want the bend back.
""")

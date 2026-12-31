import json
A=["decorator","reviewer"]
h=[
("ice-behind-unseen-wall",A,"The line across the ice from (1066,626) to (1156,566) is an unseen wall of the game. The stops data has it to (1133,570); I ran the last 23 px on to the ledge, as nothing else closes that gap. The strip of ice behind it is drawn as ground nobody reaches, with paler lines. The data stops people from the south-east only.",{"box":[1060,515,1160,632]},True),
("crevasse-pit",A,"The crevasse is a pit (data-pit), not floor: it is black, 5 to 7 yalm below the ice, and the unseen wall keeps people away from its rim. The floor data has ground at its bottom and calls parts of it reached. Not tried in the game. It gets no red arrow.",{"box":[716,400,1104,604]},False),
("ice-shelves-left-out",["reviewer"],"The pale ice shelves north and south of the crevasse are left out as sides of the cave: they lie behind the unseen wall and the crevasse. So are the two rock shelves at (1240,710) and (1210,785), about 3 to 4 yalm above the floor.",{"box":[930,430,1255,815]},False),
("shelf-ledges",A,"Inner lines close to the cave wall are ledges of rock shelves, about 1.3 to 2.5 yalm high and 15 to 25 px wide: at (890,1580), (965,1515), (1136,1478), (1280,1245), (1297,1065), (1275,883), and the ice step at (1155,600). The floor data joins most of the shelves to the floor at their ends, so they are floor. No stairs, and no red arrow needed.",{"box":[865,560,1320,1625]},False),
("exit-line-mid-cave",["decorator","reviewer","editor"],"Exit z068 is a line across the whole width of the cave at x 1057 (y 1411 to 1516), leading west; people arrive just east of it, at (1088,1464). So the cave west and south of it, down to its open mouth at (908,1640), is most likely never walked. I kept it, with full lines, as the data has it as floor, and left the mouth open with a short way on. For the editor: keep this stretch, or end the map a short way past x 1057? For the decorator: the exit label starts at x 1057; judge whether it belongs there or at the mouth.",{"box":[865,1405,1070,1690]},False)]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=b,**({"meant":True} if m else {})) for i,f,t,b,m in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Bearclaw Pinnacle (6/106), round r0

No remarks and no findings to answer. There is no game map: shapes come from the texture map, the height map and the 3D view.

## Drawn
- The cave from its south mouth to the ice, as natural ground with natural walls. The gaps in the traced lines are closed along the foot of the rock.
- Ledges at six rock shelves and one ice step (1.3 to 2.5 yalm).
- The unseen wall across the ice, with the ice behind it as ground nobody reaches.
- The crevasse as a pit.
- The south mouth open, with a short way on.

## Left out or moved on purpose
- Ice shelves beside the crevasse, and two high rock shelves at (1240,710) and (1210,785).
- Traced lines wall-tf6fa7 and wall-t761e5: they run inside the crevasse. Its rim is drawn instead.
- Where a ledge now stands in front of a shelf, the wall runs behind it.
- Rises of about 1 yalm or less, and slopes, along the wall at (980,1430), (1295,1385), (1205,1400) and (1230,1475) have no line.

## Checks
- `svgq.py finish` still names two gaps and a loose end: ledge ends left open on purpose, where the shelf or step runs out. Its two drops of 0.8 yalm are on the ice shelves left out.

## Unsure
- Exit z068 crosses the whole cave at x 1057. The part beyond it is probably never walked. I kept it; an editor decides.
- Whether the unseen wall stops people all the way to the east side. The last 23 px are my own.
- Whether anyone can get into the crevasse. If so, it is a hole or floor, not a pit.
""")

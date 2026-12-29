import json
A=["decorator","reviewer"]
h=[dict(id="canal-water",**{"for":A},text="The strips between the inner lines (edges of the walkways) and the outer lines (canal walls) are the canal, green on the game map. They are bare paper in the drawing on purpose: water goes there. It runs on through the narrow necks beside the walkways at each door, about 7 px wide.",applies_to={"box":[680,640,1376,1408]}),
dict(id="hall-canal-square",**{"for":A},text="The small closed square south-east of the large hall is open canal between the walkways, green on the game map: water, no hole or pit mark.",applies_to={"box":[977,1265,1007,1295]}),
dict(id="round-gates",**{"for":A},text="A closed round gate fills the canal at the north, south and three east passages. The canal ends at a wall line there, as on the game map, and only the walkway is open. svgq doors measures the whole gate (64 px) and reports these doors; the way people walk is 18 px wide.",applies_to={"box":[960,608,1408,1440]}),
dict(id="north-south-canals",**{"for":A},text="Known difference from the game map: it stops the north way at about y 700 and paints the south basin plain. The data has the same canal basin with a walkway at both, so both are drawn like the three in the east. Water belongs in both.",applies_to={"box":[960,640,1024,1408]}),
dict(id="west-stairs",**{"for":A},text="The game map draws a small box at the west end. It is a stairway that climbs west from x 576 to x 544, open at the top, with nothing in the data beyond. Its floor is on context and fades out; the stairs are the decorator's.",applies_to={"box":[544,759,576,777]}),
dict(id="clutter",**{"for":A},text="Crates, barrels and planks in the chambers and the large hall, wall brackets and pillar feet in the canal have no lines on purpose; measure.py drops still lists them.",applies_to={"box":[680,712,1376,1408]})]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: Rala Waterways [U], map 259/2, round r0

First drawing. There were no remarks and no findings.

## Drawn
- All walkways, chambers and the large hall as one laid floor on level 0. Every line is a built wall.
- Two sets of lines: the edges of the walkways, and the canal walls round them. The canal between them is left as paper for the decorator's water.
- The way through at the three doors where the picture lacks planks (_77r, _p72, _p73).
- A short fading way past each of the six passages and up the west stairway, all with dashed sides, as a gate or a vault lies over each.

## Moved or left out on purpose
- Walkway edges are straightened to the walkable floor, 18 px wide throughout. Traced lines were 1 to 2 px off in places.
- Left out: gate slots 4 px deep beside the doors, wall brackets, pillar feet, crates, barrels and loose planks. The drops that the check still lists are such things.
- Nothing on level 1: the one piece there is a leaning plank.

## Different from the game map
- The north way runs on to y 640 and has a canal basin. The game map stops it at about y 700.
- The south basin is a canal with a walkway. The game map shows it as plain floor.

## Unsure
- The canal ends at a wall line at the five round gates, as on the game map. If the neighbouring maps draw the canal open there, the two should be made alike. `svgq.py doors` still reports these gates.
- The west stairway fades out. The game map closes it with a small box, but the stairs are open at the top and the data has nothing beyond.
""")

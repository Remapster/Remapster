import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map fits the data everywhere: walls are whole, every way is open, the three ledges and the gate are right, and it reads like the game map with the floor it leaves out. Only two blemishes are left: the hard-cut north end of the unreached chamber and one red arrow that crowds a wall."
d['new']=[
{"role":"cartographer","cell":"C-4/b1","box":[362,446,406,464],"ids":["floor-1","wall-tcd937","wall-t81565"],"severity":"low","category":"design",
"title":"The unreached chamber's north end is cut off hard",
"text":"At y 448 the floor and its two pale walls stop in one straight, hard edge, right on a grid line, while the four passages fade out. The way is rightly open there, as the zone's data ends (F-04), but its picture shows such an open end fading. Right would be a soft end: for instance a short floor of at least 32 px in context, from (366, 448) to (402, 448) northward, so that compose fades it, with sides as pale as the walls they go on from. It is no exit and gets no label or arrow. If compose cannot fade an end that is neither exit nor passage, or draws the sides in full strength, leave it as it is and say so."},
{"role":"decorator","cell":"G-12/c1","box":[902,1455,940,1555],"ids":["one-way-south"],"severity":"low","category":"readability",
"title":"The head of one-way-south crowds the hall's west wall",
"text":"The left wing of the arrow's head ends about 2 px from wall-t445ba, near (911, 1478), and its light border bleaches a piece of that wall. E-09 wants room round the head. Move the arrow some 6 to 8 px east along ledge-t664d4, or turn it a little more to the east, so that wing and border keep clear of the wall; the head must also stay clear of stone-s1 at (956, 1462), and the tail in the tunnel. one-way-north and one-way-west are fine."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 160/2, Den of Rancor

All 45 cells looked at. Two findings, both low: the hard-cut north end of the unreached chamber (cartographer) and the red arrow one-way-south, which stands too close to a wall (decorator).

What the checks flag and why it is fine:

- Lint, 2 loose ends at (366, 448) and (402, 448): the zone's data ends there. How that end looks is the first finding.
- Doors _4g3 to _4g6: the four lantern posts south of the gate. _4gc: at the lantern tower. None is a way through a wall.
- Drops: the tallest listed are the sides of the standing stones, small objects on the floor.
- N-13: the game map shows only its compass there.

What I am unsure of:

- The arrow of the exit to the Sacrificial Chamber starts west of the unreached chamber, some 160 px from the zone line at (496, 525). By E-05 it starts where the drawn way ends, but here it points out of a closed wall. The pale lines show where the map changes, so I did not raise it. An editor may prefer it nearer to the zone line.
- In the southeast chamber, wooden posts stand between some of the rock pillars. The walkable floor runs through between them, so the map shows those gaps open. I could not try in the game whether a player fits through.
- The heights run from -47 to -21 yalm, but the tone hardly changes, as mapgen's own heights give steps of 15 yalm. The gate hall, 10 yalm below the main hall, looks the same as it. I took that as the rule's result (H-01) and raised nothing.
""")

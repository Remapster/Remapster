import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right in every way people walk: the north islet is open at its ramp, the six small islets have their lines, and the covered ways to map 147/15 run on between dashed sides. Nothing is left for the roles. Three low blemishes stay with compose: no fade on the covered ways, the mud fill painted over the walls, and the hard end of the mud at the west exit."
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-46 is open on the north-west side, the ramp floor-40 leads in between its two edges with a clear mouth at the mud, and reach no longer lists the islet."},
{"id":"F002","status":"fixed","why":"The four pieces have the paper colour and dashed sides, follow a bend and keep clear of wall-15; the far ends are open. I checked the bend at (775,978) in the 3D view of the zone: the way turns south-west there, as drawn. What is left, the fade, is compose's and has its own new finding."},
{"id":"F003","status":"fixed","why":"All six islets have a closed line and their own floor, clear of the banks and of each other, and the mud fill leaves them free."},
{"id":"F004","status":"fixed","why":"The wide bands at the bends and along the bridges are gone. Hairlines of about 1 px stay in places because compose shifts the bank and not the fill, and paints the fill over the walls: the decorator's reason is good, and the rest is a new finding for compose."},
{"id":"F005","status":"open","why":"Still so: the green ends in a straight edge at x 575 at full strength while ground and banks fade. It waits for compose."}]
d['new']=[
{"role":"compose","cell":"F-8/c1","box":[752,973,787,1000],"ids":["floor-33","floor-34","floor-35","floor-36"],"severity":"low","category":"design","title":"The covered ways to map 147/15 do not fade out",
"text":"Past the cut each way goes on for about 35 px in an even paler tone, with dashes at full strength, and stops square; a straight tone seam shows where the context piece begins. E-02, E-03: it fades out softly to nothing at the open end. The cartographer drew floor and sides, but the fade that the west exit gets does not come here; it seems to be skipped where the way runs under floor of this map. Also in: H-7/c2, J-6/d3 and K-6/a4, K-8/d2."},
{"role":"compose","cell":"F-10/a2","box":[640,1220,760,1300],"ids":["mud.south","mud.north-west","mud.east"],"severity":"low","category":"design","title":"A ground fill on decorations lies over the walls and misses their wobble",
"text":"The mud fill is painted over the bank lines, which look half green where they touch, and it does not get the slight shift that compose gives the banks, so pale hairlines of about 1 px stay at some bends, such as at (731,1238) and (729,1265). Right: such a fill lies between floor and walls, so that it can run to the wall line and the wall covers its edge (S-01). See the handoff mud-over-walls. It shows only up close, along most mud banks."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r1 of 147/1

F001 to F004 are fixed. F005 stays open for compose, with two new low findings for compose. Nothing is open for the roles.

Unsure of:

- **The bend of the covered ways.** I checked one of the four, at (775,978), in the 3D view of the zone. The other three have the same shape, turned.
- **The ramp to the north islet.** Its floor and slope are clear in the data; I did not see it walked in the game.
- **The small islets.** They follow the rule for drops, but the game map leaves them out. The editors may want fewer.
- **The mud's green** is the pond colour, though mud is walked on; there is no class for mud.
- **Drops** still lists 79 places. By their positions and the pictures they are huts, rocks, landing stages and stair mouths; I did not go through them one by one.
""")

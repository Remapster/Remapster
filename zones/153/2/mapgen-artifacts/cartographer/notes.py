import json
h=[
("pond-cut-out",["decorator","reviewer"],"The pond and its four streams are cut out of the floor, down to the lip of the north, west and east passages and to the rock in the south basin. The banks have no wall line: they are edges of water inside the floor, so the shore line and the water are the decorator's. Without them this area looks like bare paper. The game map draws no water here, but the 3D shows it. The water data ends at the straight lines x 768, y 768 and x 1280; the 3D shows the water going on to the lips at about y 750, x 750 and x 1299, so please fill it up to there.",{"box":[748,748,1300,1412]},0),
("across-the-water",["reviewer","decorator"],"The northeast floor and the island touch no other floor: water lies on every side. The passages in the north, west and east also open only onto the streams. No bridge was found, so players must wade. That the water can be waded is assumed from this, not measured.",{"box":[974,750,1300,1076]},1),
("great-tree",["decorator","reviewer"],"The island is plain floor on purpose. The ring of traced lines on it is the foot of the great tree's trunk, about 50 px across round 1026,1022, and is left out. The tree needs a landmark there, or the island makes no sense.",{"box":[974,972,1078,1076]},0),
("steep-passages",["decorator","reviewer"],"In the north, west and east passages the ground falls from about 16.5 to 6 yalms within some 30 px, just past the lip. About 13 px of it is too steep for the walkable floor data. The traced lines across are left out, so that the ways stay open. Whether players can climb back up is not known, so no one-way arrow is asked for.",{"box":[704,704,1344,1042]},0),
("exit-cloister",["decorator","reviewer"],"The exit to Cloister of Storms lies across the tunnel at about x 1270. Behind it only a short piece is drawn, round the bend to y 1616, fading out. The data has more floor on to a chamber at y 1728; it is left out on purpose, as the zone line fills the tunnel. The tunnel turns south there, while the exit's arrow points east.",{"box":[1216,1520,1310,1730]},0),
("south-basin-wall",["reviewer"],"The basin's wall runs along the foot of the rock, where the water ends. The game map's outline lies up to 40 px farther south there.",{"box":[1008,1290,1130,1416]},0)]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a,**({"meant":True} if m else {})) for i,f,t,a,m in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, map 153/2, r0

There were no remarks and no findings.

## Drawn
- The great cavern with natural walls and natural ground, in four parts round the pond, and the island.
- The five passages, open, each with a short way past the map's edge.
- The southeast tunnel, which the game map leaves out, up to the exit to Cloister of Storms.

## Moved or left out on purpose
- The traced lines were joined into long walls and simplified. Doubled lines at the niches are one wall now, the outer one.
- Left out: the ring at the foot of the great tree, the lines across the three steep passages, the rock ledges on the cavern wall (levels L1 in the brief), and loose rock in the niches.
- The south basin's wall follows the foot of the rock, not the game map's outline farther south.
- The banks of the pond have no line from me; the shore is the decorator's.
- The tunnel and chamber beyond the exit are cut short at y 1616.

## Unsure
- Whether the tunnel and chamber behind the exit can be reached. I took it that they cannot, because the zone line fills the tunnel.
- Whether people can climb back up the steep north, west and east passages.
- That the water can be waded. The northeast part, the island and three passages have no other way to them.
""")

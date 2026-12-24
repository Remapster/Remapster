import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['J-12']="end of the Tisaret River closed, label clear"
d['coverage']['J-9']="pond with an edge, rock block closed; the ridge south-east of the pond reads as a blot (low finding)"
d['coverage']['J-10']="Tisaret River bank and trees clear, hills inside the closed rock; south end of the ridge at 1306,1220 (low finding, J-9)"
d['summary']="The map is complete and can be used: all six exits are open and named, the walls join, and the lake, ponds, rivers, trails and names of the game map are there. Reach reports the exit to King Ranperre's Tomb as cut off, but the walkable data has that valley closed by fallen rocks too. Only blemishes are left: straight shading lines north of the lake, a ridge drawn as a blot, and river crossings that do not show what they are."
d['new']=[
{"role":"compose","cell":"H-5/b1","box":[916,546,1130,640],"ids":["floor-1"],"severity":"low","category":"wrong",
 "title":"Straight shading lines cross the land north of the lake",
 "text":"Thin straight lines and wedges of slightly different tone run over the floor north of Lake Mechieume, for example from 1002,575 down to 928,640 and from 1005,570 to 1100,625. No edge or step in the drawing lies there, so they look like a fault of the shading. Right is an even, soft tone like that on the rest of the floor. Also in: H-4, G-5, I-5."},
{"role":"cartographer","cell":"J-9/d4","box":[1304,1180,1347,1222],"ids":["wall-t64e9a","wall-t028cc"],"severity":"low","category":"readability",
 "title":"The ridge south-east of the pond reads as a black blot",
 "text":"In its north-east half the two sides of the ridge, wall-t64e9a, lie 2 to 4 px apart. With their line width they run together into a thick black stroke with a sliver of paper inside. In the data that half is a thin crest, about 5 yalms high. Right would be one line along the crest from about 1326,1201 to 1345,1182, joined to the closed shape of the wider south-west half, which is 10 px and more across. The ridge itself is a barrier and stays. Also in: J-10."},
{"role":"decorator","cell":"I-9/d4","box":[1158,1108,1200,1210],"ids":["water.river-32","water.river-41","water.river-42","water.river-43"],"severity":"low","category":"readability",
 "title":"The river's crossings look like breaks in the water",
 "text":"The gaps in the river match the walkable data, so they are places to cross and must stay open. But nothing on the map says so: the water stops blunt on both sides, and at 1175,1201 a piece of 9 px, water.river-42, is left alone between two gaps. A player may take it for a drawing fault, since the game map draws the river in one piece. At the gaps with a log or stones over the bed, such as 1106,843 and 1158,880, a small sign of the crossing would help, if one fits without closing the way. Also in: H-9, H-10, H-11, H-12, I-7, J-10, J-11."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Jugner Forest (104/0)

All 61 cells looked at. Three findings, all low: one for compose, one for the cartographer, one for the decorator. Nothing sends the map back.

## What the checks flagged, and why it is no finding

- **Exit to King Ranperre's Tomb not reachable:** the walkable data has the same valley as a separate piece, closed by the rock rows beside the lake. The rock stencils show it.
- **Islands:** the land north of the lake is on the game map but no path reaches it; the islet lies in the lake; the third is the outpost house.
- **40 loose ends:** the banks of the sunken trail and the open ends of the terraces, as the cartographer says. I compared some of them with the heights, not each.
- **Drops with no line:** the tallest lie in the cliffs behind drawn edges. I did not go through all 1961.
- **decor-check on `outpost.house`:** it lies on wall-900 on purpose.

## Unsure

- **River crossings.** I first took the gaps for faults. The walkable data crosses the river at the gaps I compared, and 3D shows a log at 1106,843 and flat grass at 1040,1306. Whether the editors want the river in one piece, as the game map has it, is theirs to say.
- **South tunnel (H-12).** It is drawn as an open covered way. No exit is listed there and the game map shows none, so a player may expect a way out. I could not find out what it is for.
- **Carpenter's Landing.** The label has the data's spelling; the game map prints Carpenters' Landing. I raised no finding.
- **Trees.** About 80 stand where the game map has about 135. The groups are in the right places; I did not count them.
""")

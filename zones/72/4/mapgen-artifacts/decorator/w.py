import json
st=["stair-%d"%y for y in (1110,1115,1120,1125,1130)]
t=["teleporter-west","teleporter-east","teleporter-middle"]
R=[
("F005","The label \"Silver Sea Remnants\" is there, type place, centred at (1024, 384), without the flourishes. F004 asks compose for the same name in the line under the title: if both are done, it stands there twice.",["map.name"]),
("F006","The stencil is there in its own size, tail on the hall between the two north column bases, head on the west side of the low court. It is turned a little to the left of straight up (rotate -102), because pointing straight up it touches a column base wherever its tail starts on the hall. It crosses the ledge once, at the west shoulder of the half-round balcony, and its red shape touches no platform, base, pillar or outer wall; the nearest is under 2 px away. So that it fits, the stencil's anchor lies about 6 px on the hall side of the ledge.",["drop-1"]),
("F002","The five lines now run from x 1018 to 1030, at the same heights on the map.",st),
("F007","The outline of all three is rm-s-decoration. As the finding describes the platform of the other maps as a plain square, the circles inside (teleporter-west-top, teleporter-east-top, teleporter-middle-top) are gone too.",t+[i+"-top" for i in t]),
("F008","The twelve dots are gone; the four bases are as they were.",["column-%d"%i for i in range(1,13)])]
json.dump([dict(id=a,reply="fixed",text=b,changed=c) for a,b,c in R],open("out/replies.json","w"),indent=1)
H=[dict(id="name-and-title",**{"for":["reviewer"]},text="Silver Sea Remnants is now a label at (1024, 384), as F005 asks. F004 asks compose for the same name in the line under the title. Only one of the two is needed.",applies_to={"box":[830,340,1220,430]}),
dict(id="drop-arrow-place",**{"for":["reviewer"]},text="The one-way arrow at the low court leans to the left and its anchor lies about 6 px off the ledge on purpose: this is the place found where its full size crosses the ledge once and clears platforms, column bases, pillars and the outer wall. Whether the game lets people jump down there is not shown in the files.",applies_to={"feature":"drop-1"}),
dict(id="hall-landmarks",**{"for":["reviewer"]},text="The three teleporter platforms and the four column bases are not on the game map. They come from the texture and height maps. The west and east markers lie about 4 px beside the middle of their platforms; the platforms stand where the data has them.",applies_to={"box":[968,912,1080,1024]})]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("# Decorator, map 72/4, round r1\n\nThere are no remarks. Five findings, all fixed.\n\n"+"\n".join("- **%s**: %s"%(a,b) for a,b,c in R)+"""

## As before
Platforms, column bases and the south stairs come from the texture and height maps. There is no water and no exit.
The cartographer's two new pillars in the low court touch nothing of the decor.

## Unsure
- The name may come twice, once as this label and once from the title (F004).
- The arrow has little room: under 2 px to the nearest shape, and its light border lies softly over the lines beside it. Whether people can jump down there is not known from the files.
""")

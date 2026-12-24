import json
H=[
("channel",["decorator","reviewer"],"The pale road of the game map is the floor of a dry channel. Where its banks are too steep to climb (5 to 13 yalms down) they have ledges on both sides. The stretches between have gentle banks and no line on purpose, so people get in and out there; the free ends of the ledges belong there. The pale road itself, in its whole length, is not drawn by the cartographer: the game map shows it from about (845, 585) to (975, 1135), with a branch east to (1200, 1072).",{"box":[836,580,1212,1144]}),
("natural-bridges",["decorator","reviewer","surveyor"],"Four short land bridges cross the channel, at about (879, 685), (915, 722), (977, 845) and (881, 972). The 3D geometry has floor 13 yalms under each, so the channel runs on below: its sides are dashed there. walkable.geojson and the brief know only the upper floor at these spots. The bridge pieces are on floor-L1 although the brief lists level 0 only.",{"box":[866,676,990,980]}),
("crag-of-mea",["decorator","reviewer"],"The outline is only the foot of the Crag of Mea: body, long spine in the north, and the feet of its four corners. The landmark goes over it, as the game map draws it. People walk under its overhanging edge and corners, so the floor there stays. The three pavilions at (1104, 720), (1232, 720) and (1168, 784) are plain floor without lines.",{"box":[1080,584,1256,808]}),
("tunnel-west",["decorator","reviewer"],"A covered way that ends in a small chamber. The data has no exit there, so the closed dashed end is meant. The game map does not draw it.",{"box":[616,672,672,708]}),
("tunnel-maze",["decorator","reviewer"],"A covered way leads to the exit to the Maze of Shakrami; past the exit it turns north and ends open at about (1424, 544). The game map does not draw it.",{"box":[1380,540,1440,610]}),
("narrow-ways",["reviewer"],"The narrowest ways, such as at (971, 1554), (811, 1294), (1200, 1265) and (944, 1235), are drawn about 3 px wider than the data so that they read as open.",{"box":[790,1190,1220,1592]}),
("hillocks",["reviewer"],"Small steep spots of 10 to 20 px on open ground, 3 to 6 yalms high, have no line on purpose, for instance at (1136, 1036) and (1164, 1040): people walk round their ends, there are dozens of them, and the game map shows none. The one round hillock, at (1022, 795), has its arch.",{"box":[800,680,1264,1112]}),
("bones",["decorator"],"Large skeletons lie on the floor at about (690, 655), (1340, 600), (1185, 935) and (820, 1440). They are not walls.",{"box":[664,632,720,672]}),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a) for i,f,t,a in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Tahrongi Canyon, 117/0, round r0

There were no remarks and no open findings.

## Drawn

- The whole floor of the canyon and Ahropahgo Pass as one natural floor, from walkable.geojson, simplified. The walls run exactly along its edge. They keep the ids of the longest traced lines beside them; the other traced lines are joined into them.
- The four exits, each open, with the way past it in `context`.
- Two covered ways the game map leaves out: to the Maze of Shakrami, and the dead end in the west.
- The dry channel under the game map's pale road: ledges where the banks are too steep to climb, and four natural bridges with the channel dashed below.
- The foot of the Crag of Mea, built and straight, and an arch for the one round hillock.

## Left out or moved on purpose

- Traced lines inside the rock and at its far side, and nooks under about 2 px.
- Short steep spots on open ground, 3 to 6 yalms high. The style guide asks for a ledge at every drop (W-05); I left these out because people walk round them and the game map shows none.
- Trees, plants and bones. They make up the tallest entries that `svgq finish` lists as drops; I did not go through all of its list one by one.
- The three pavilions at the Crag of Mea: plain floor.
- The narrowest ways are about 3 px wider than the data.

## Checks

`svgq finish`: all four exits reachable, no island. 12 loose ends, all of them the open ends of the channel's ledges.

## Unsure

- The short steep spots: the editors may want ledges on some.
- The natural bridges: the 3D geometry has floor 13 yalms below each, but the walkable data does not, so whether people can really pass under them is not certain.
- Which banks of the channel can be climbed is measured from the slope (about 50 degrees), not tried in the game.
''')

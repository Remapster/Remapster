import json
dr=['decorator','reviewer'];er=['editor','reviewer'];de=['decorator','editor','reviewer']
b=lambda *a:{"box":list(a)}
H=[
("arena-closed",dr,"No exit in the data, so the rim is closed all round (T-06). The floor is one island on purpose.",b(562,388,1487,1664),None),
("shelf-nw",er,"North-west shelf, 1 to 2 yalms over the ice behind a closed ledge. No way up was found: the bank is steep all along, and the crack behind the ice spikes at (900, 650) is steep rock. Drawn as a part nobody can reach (F-03): floor with pale walls. Please confirm in the game; if nobody can get up, F-05 (bare paper) is the other reading.",b(560,558,914,860),True),
("shelf-ne",er,"North-east shelf: as shelf-nw, no way up found, pale walls.",b(1136,642,1448,975),True),
("shelf-se",er,"South-east shelf, with its arm to I-10: as shelf-nw, no way up found, pale walls.",b(1088,950,1487,1330),True),
("shelf-sw-way-up",er,"The data calls the south-west shelf out of reach, but the drawing opens it: its walls have full strength. The walker itself gets from the south tunnel up the short steep slope at (960, 1240) onto the strip along the wall, and stops at x 882, where the height map shows level floor about 1 to 2 yalms wide between the ice spike and the wall. The slope measures about 45 to 50 degrees. Please try it in the game. If it is shut, close the ledge at (965, 1241) and make this shelf pale like the others.",b(850,1130,975,1275),None),
("sw-alcove",dr,"High alcove behind the ledge at x 770, about 2 yalms over the shelf. No way up found, so its walls are pale.",b(668,1020,780,1172),True),
("ledges-down",dr,"People can drop from the south-west shelf to the ice, and the way back up is in the same cave (G-9): no red arrow is needed. The pale shelves have none either, as nobody is known to get onto them.",b(714,850,970,1235),None),
("ice",dr,"The clear ice and the snow patches on it are one level floor at about -0.7 yalm. The traced lines round the patches and the drops listed there belong to the bed under the ice and are left out on purpose. The map would gain from something that shows the ice.",b(728,664,1320,1228),None),
("pit",de,"A shaft about 7 yalms deep, black at the bottom, with unseen walls on its north and south-west sides. Its bottom is closed in, no way leads on and the data has no exit there, so it is a pit (W-12), not a hole. The west side has no unseen wall in the data. Does anything happen to people who drop in?",b(1304,1450,1395,1542),None),
("pit-strip",dr,"The raised strip south-east of the pit lies behind an unseen wall that stops people both ways. It is left out, and the wall is drawn in its place.",b(1306,1528,1390,1582),None),
("door-062",de,"Door _062 stands across the north tunnel with no wall or room at it. The 3D view shows no gate there, only a black tunnel end. The way is left open and the floor behind it is drawn as cave. It may be a gate that opens and shuts, or the point where people start.",b(1105,376,1155,476),None),
("pillar-way",dr,"The narrow way round the small pillar is 2 to 3.5 yalms high. The data has its opening on the east side only, at (1158, 1441); the west side is a ledge.",b(1062,1366,1180,1484),None),
("ice-spikes",dr,"The small closed outlines are groups of ice spikes. Smaller ones have none, at (1130, 1117), (1195, 1075), (760, 1080) and (1288, 737); a stencil could show them.",b(740,680,1300,1470),None),
]
o=[]
for i,f,t,a,m in H:
  e=dict(id=i,**{'for':f},text=t,applies_to=a)
  if m:e['meant']=True
  o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=1)

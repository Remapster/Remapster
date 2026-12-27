import json
B=lambda i,f,t,b,m=False:dict(id=i,**({'for':f} if f else {}),text=t,applies_to={'box':b},**({'meant':True} if m else {}))
D,R=['decorator','reviewer'],['reviewer']
h=[
B('vozold-reached',R,'Vozold Island is reached only through other zones, so its floor is an island in this drawing. Players do get there: normal lines, not paler ones.',[196,680,728,1340],True),
B('west-islet-reached',R,'The west islet is reached only from Halvung, by the tunnel in its south. Normal lines, as the surveyor asks.',[740,1092,862,1244],True),
B('south-islet-floor',R,'The brief calls this floor a room behind door _1p7. It is open ground on the game map and in the texture, so it is natural floor. No path in the data reaches it, so its lines are the paler ones for land players cannot reach. One hint against that: a small stone object stands here (_1p7, 1150, 1489), and its like stands at the south tip of the main island (_1p6, 1152, 1327), facing it across the water. If the two are a way over, the lines go back to full strength.',[1120,1474,1176,1528],True),
B('undersea-tunnel',D,'The tunnel to Alzadaal Undersea Ruins (z1pm) runs under the north-west canyon, about 20 yalm down, and comes out south of it. The canyon wall crosses it on purpose, and its dashed sides show through the canyon floor. No stairs or doors there.',[866,756,952,914],True),
B('tunnel-under-canyon',D,'A tunnel joins the two canyons and passes under the south edge of the canyon above. The dashed sides cross the wall on purpose; the canyon has no way down there.',[1322,936,1368,964]),
B('exit-z1p2',D,'This exit lies in a tunnel under the canyon floor. Its dashed sides stop just inside the canyon: a floor piece past the exit would have shown as a pale strip on the open ground, so there is none.',[1396,964,1434,1050]),
B('bent-exit-ways',D,'The ways past z1p4, z1p8, z1pc and z1pe run straight on in the data, under a canyon or out to sea. Here they bend aside in the rock, so that their dashes do not cross a canyon wall, open floor or the coast. At z1pe the bend starts about 34 px before the exit line, at (564, 1167); the arrow belongs at the new end, about (562, 1195).',[556,752,1180,1236]),
B('ramparts',D,'The pale bands with round turrets are ramparts, walked on top, 8 to 9 yalm over the ground. The curved lines beside the turrets are ramps up, open where they join the walk; they are drawn a little wider than they are. The short pale lines across a band mark a gate people pass under. A small mark at each gate would help.',[916,940,1202,1108]),
B('rampart-ends',R,'The outer ends of the ramparts run into the rock; the game map shows them so too. They are cut a little shorter there than in the data.',[956,926,1024,1096]),
B('coast-by-game-map',D,'Where the data has no coast (the north and east of the main island, the west and south of Vozold, the south of the south islet, and all of the land in the south-west, south and south-east), the coast is the game map\'s. Two parts lie further out than on the game map, so that the tunnels stay on land: at the east exit z1p0 and on the south-east of Vozold.',[80,350,1980,1970]),
B('lava-tongues',['decorator'],'Lava runs into the sea at the coast here and at (490, 760), (1050, 1230) and (1280, 1100). No lines are drawn for it; the floor has none of it.',[1326,1044,1390,1092]),
B('volcanoes',['decorator'],'The game map draws a volcano north of the canyons, about (1090, 550), and one on Vozold at about (510, 910), over the tunnels. The land there is left empty for them.',[330,390,1400,1010]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)

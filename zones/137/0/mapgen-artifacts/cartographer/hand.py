import json
a=['decorator','reviewer']
H=[]
def h(i,t,box=None,meant=False,who=a):
    e={'id':i,'for':who,'text':t}
    if box: e['applies_to']={'box':box}
    if meant: e['meant']=True
    H.append(e)
for n,b in {'g9':[895,1102,929,1136],'g8-east':[886,1050,903,1088],'h8':[969,979,1005,1012],'g8-h8':[951,1036,968,1076],'h9':[1036,1072,1064,1110],'g8-west':[845,1020,872,1056],'f7':[761,917,788,946]}.items():
    h('camp-wall-'+n,'A piece of fortress wall, drawn as a plain built outline. It is solid; the floor runs on under it, nobody goes in.',b,True)
h('fort-i6','A small fort set into the ledge between the upper and the lower field, with a door painted on its south face. Solid, nobody goes through. The ledge joins it on both sides. A landmark.',[1110,820,1132,839],True)
for n,b in {'h6':[1051,825,1070,844],'i7':[1175,951,1190,967]}.items(): h('tower-'+n,'A dark tower with four points on the field, solid, drawn as a small built square. A landmark.',b,True)
h('crevices','The long shapes across the west terraces are deep crevices: pits (data-pit), no walked floor below. The ways up run round their ends. The game map draws nothing west of about x 640.',[540,840,704,1060])
h('covered-ways','Paper floor with dashed sides is a tunnel. Those at the north, northeast, east, south, southwest and F-7 end blind in the rock: dashed round the end, no exit there. Two more, at (944, 1219) and (1265, 831), are ways under rock where the game map breaks the way off; their ends there come from the game map.')
h('outer-cliffs-pale','Cliffs on the high land nobody reaches, drawn with data-unreached so that they step back behind the field. Pieces the pictures cut come from the game map. They are left open where a tunnel passes under them (north, northeast, east, south).')
h('crater-round-hill','The oval at (1154, 917) and the two rings at (1024, 768) are a crater and a round hill on high land, no pits in the floor. From the game map.')
h('castle-gate','The gate of Castle Zvahl Baileys [S] stands over the way at z3t2; its raised foot on both sides, two pieces of floor nobody walks, is left out as part of the building. A landmark would help here.',[466,915,536,973])
h('gate-k9','A dark gate stands across the way at door _3t0. The way is drawn open; the gate posts are too small to draw. A landmark would help.',[1336,1158,1352,1178])
h('trees-rocks','Tree trunks and small rocks have no outline: floor runs on under them. Bare trees stand in groups at H-6, H-7, I-7 and J-7; rocks lie round the camp walls.',who=['decorator'])
json.dump(H,open('out/handoff.json','w'),indent=1)

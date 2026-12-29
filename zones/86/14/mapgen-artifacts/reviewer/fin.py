import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave reads at once: two wings that end in ledges over the main hall, two ways down to a ring of caves with three ponds. Walls, doors, passages and ponds agree with the data and the game map. One small jag in a wall is the only blemish."
c=d['coverage']
c['H-7']="passage to 86/9 open, horns at the pools left out as on the game map; small jag in wall-t4032c.1 at b2 (low finding)"
c['H-9']="cave ring round the rock as on the game map, north pond in place; stairs on the west slope stand on rock steps that show in the texture"
c['I-9']="way south follows the data; stairs on both slopes stand on rock steps that show in the texture and, on the northern one, in 3D"
c['I-10']="passage to 86/15 open; the way past it bends south-east as the cave does in the whole zone's geometry"
d['new']=[{"role":"cartographer","cell":"H-7/b2","box":[1007,870,1021,890],"ids":["wall-t4032c.1"],"severity":"low","category":"design",
"title":"Small jag in wall-t4032c.1 beside the pool",
"text":"At (1013, 874) the wall turns back on itself to (1015, 879) before it goes on south to (1009, 887). It is the edge of a rock hole that is rightly closed here, about 2 px deep, and it reads as a kink in the line. The game map has a smooth bend. W-07 lets nooks this small go: let the wall run in one soft bend from (1025, 873) to (1009, 887), without the point at (1015, 879)."}]
json.dump(d,open(p,'w'),indent=1)

import json
R=["decorator","reviewer"]
def e(i,t,box,f=R,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":box},**k)
h=[
e("crag-gone","Row 1: the Crag of Holla, its four corner pieces and the two thin walls east of it are taken out. The ground is open grass, so it is plain natural floor. Take out its landmark and name too.",[1280,960,1592,1144]),
e("k8-hillocks","Row 1, new ground: two grass hillocks about 8 yalms high stand here, about 1 in 3 steep and walkable. Each has the thin arch on its north side (H-03). The game map does not draw them. The hollow at 1344,995 is gentle and has no line.",[1310,960,1440,1140]),
e("k8-stones","The small upright things in lines round K-8 include narrow stone pillars, seen in 3D from 1360,1150 and 1330,1190, not only trees as the surveyor says. They are too small for a wall line (W-08), so none is drawn.",[1240,920,1448,1160],["surveyor","decorator","reviewer"]),
e("east-bay","Rows 2 and 16: the way out to the east is gone. The bay is closed by rock and reaches further east than on the original; it follows the heights and the game map.",[1564,808,1712,1056]),
e("south-bay","Rows 3 and 15: the way out to the south is gone. The floor ends at the rock at about y 1520.",[1056,1490,1188,1652]),
e("north-way","Rows 6 and 11: the exit is gone, but the way behind it is open ground and the game map draws it, so it is map floor now and ends in a closed bay at the north.",[553,316,672,465]),
e("maw-marker","The marker maw_abyssea_right at 620,358 lies on the rock, about 8 px west of the drawn wall: the ground is 18.8 yalms high there, the floor beside it about 0. I kept the wall at the foot of the rock. Look at the marker's place.",[610,345,660,395]),
e("tunnels-gone","Rows 4, 5, 7 to 10 and 12 to 14: the covered ways and cave mouths are taken out and the gorge lines meet at their tips. Take out the names and arrows of Ordelle's Caves.",[780,640,1530,1405]),
e("f7-ledge","Row 8: the ledge now runs on across the old cave mouth, where the rock face has a drop of 3 to 6 yalms.",[784,905,848,940]),
e("j7-tip","Not in the table: the south tip of the K-6 gorge was open on the original. The surveyor names a filled mouth there and the ground drops 4 to 8 yalms, so its two lines now meet.",[1284,850,1310,890]),
e("gorge-h10","The gorge is closed all round, as its tunnel is gone: people can drop in but the drawing shows no way out. This is meant.",[900,1250,1080,1402],meant=True),
e("gorge-k6-north","The gorge is closed all round, as its tunnels are gone. This is meant.",[1255,678,1432,766],meant=True),
e("gorge-k6-south","The gorge is closed all round, as its tunnels are gone. This is meant.",[1286,738,1528,888],meant=True),
e("h10-gap","The ledge north of the gorge keeps the gap it has on the original: the table lists no new ground there, and in 3D a grass path climbs between the rocks.",[1030,1205,1056,1220]),
e("hollow-i7","The covered way in the rock at I-7 stays, as on the original: the hollow is still there. The game map does not draw it.",[1124,836,1144,868]),
e("ponds","The four ponds are gaps in the floor at the place of the data, for the water. The one at 976,881 is whole now that the tunnel into it is gone.",[966,872,1073,945],["decorator"]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)

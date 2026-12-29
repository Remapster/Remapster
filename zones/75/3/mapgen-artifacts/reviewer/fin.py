import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now shows the wall cross in the middle chamber, the six teleporter platforms and the plinths and columns of the four halls, all where the data has them. The walls join and every spot can be reached. No new fault found."
d['changes']=[
 {"id":"F001","status":"fixed","why":"wall-1 and wall-2 cross at (1024, 960) and end at the four outer columns of the height map; the 3D view shows the high panels. The ways round the cross stay open."},
 {"id":"F002","status":"fixed","why":"All six platforms are drawn at the positions named, each a 20 px square with a disc of radius 6. The square fits the raised platform in the height map, checked closely at (896, 896)."},
 {"id":"F003","status":"fixed","why":"All four halls have the four plinths and the column. In the north hall they lie on the shapes of the texture and height maps, and the other three halls have the same shapes round their middles. The files of 75/1 are not in this sandbox, so the likeness to its drawing is not checked."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))

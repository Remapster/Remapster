import json
r=json.load(open('round.json')); print('new_remarks',r.get('new_remarks'))
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear chain of ten chambers from the exit at L-9 down to the last chamber at G-8. Walls, gates, drops, arrows and the exit label agree with the data, and the way can be followed without help. One blemish is left: 18 small towers touch the ledge of their shelf."
c=[('1','1-1 1-2'),('2','2-1 2-2'),('3','3-1 3-2'),('4','4-1 4-2'),('5','5-1 5-2'),('6','6-1 6-2'),('7','7-1 7-2'),('8','8-1 8-2'),('9','9-1 9-2')]
ids=['cage-tower-'+x for _,s in c for x in s.split()]
d['new']=[{"role":"decorator","cell":"E-7/a2","box":[586,856,606,879],"ids":ids,"severity":"low","category":"readability",
"title":"The towers on the 18 shelves touch the ledge",
"text":"On each shelf of the nine upper chambers the outline of the tower runs into the line of the ledge in front of it. Here a corner of cage-tower-7-2 (593,866, 6 x 6 px plus its outline) meets ledge-22 near (601,872), and the two dark lines read as one blot at normal size. Measured from edge to edge, all 18 overlap their ledge by 0.3 to 0.7 px; the four in the last chamber (cage-tower-10-1 to 10-4) have about 2 px free and read well. Right is a thin strip of bare paper all round the tower: for example a square of 5 px, moved 1 px towards the chamber wall. In the texture the tower here is about 5 px wide, round (596,868). The ledges stay as they are. Also in: F-5, F-6, G-7, H-6, J-7, K-7, K-8, I-8, D-9, E-9, E-10, G-10, G-11, H-10, I-10."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))

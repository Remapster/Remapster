import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-10":"unchanged, ways and bridge join","J-10":"second hut of the east camp clear of the wall; the rest unchanged","J-11":"unchanged, south end of the river and its pool closed"})
d['summary']="The palisade west of the crossing now closes the way, with a red arrow over it to the east, and the huts stand in all three camps. Walls, ways, exits and names are right. What is left is one blemish for compose: the light border of the red arrow pales the lines it touches."
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-51086 runs from wall to wall without a gap, at the place of the stakes in the data; reach finds the floor west of it cut off, as meant"},
{"id":"F002","status":"fixed","why":"the shaft crosses the palisade along the plank and the head lies on the floor of the crossing, pointing east. The anchor 34 px west of the line is fine: with it on the line the head would lie past the crossing, and the stencil keeps its size"},
{"id":"F003","status":"fixed","why":"all 25 huts have a straight outline at their place, turned as in the texture and clear of walls and each other. The added one, wall-51087, stays: the 3D view shows the same tent there"}]
d['new']=[{"role":"compose","cell":"F-9/c2","box":[712,1108,816,1142],"ids":["oneway.palisade","wall-51086"],"severity":"low","category":"readability",
"title":"The light border of the red arrow pales the palisade and the walls",
"text":"Round oneway.palisade the paper-coloured border lies over the lines: wall-51086 is about half as dark as the other walls, and wall-946 and wall-t65635.1 fade in steps on both sides of the arrow. The palisade is the very line the arrow is about. L-06 lets a halo take away from fills, but from no line, and E-09 asks for a soft light border only. Right: the border lies under the walls, or leaves them out, and the red arrow itself stays on top."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

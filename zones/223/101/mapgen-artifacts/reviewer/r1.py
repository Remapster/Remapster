import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The deck stairs now end in a solid line over the landing, so the map no longer shows a way there; the real way through the side rooms reads at once. The rest is as before: clean, joined and open. One blemish is left for compose: the drop at that line has no shadow."
d['remarks']={}
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-13 closes the top of the stairs towards the landing, x 973 to 1075 at y 869. As the edge of a 5 yalm drop it is asked for by W-05 and F-07, so no exception to E-01 is needed."},
{"id":"F002","status":"fixed","why":"wall-13 joins wall-9 and wall-10 at both corners, wall-t15504 stays dashed below it, and the foot of the stairs at y 1055 is open."}]
d['new']=[{"role":"compose","cell":"H-7/c2","box":[973,837,1075,869],"ids":["wall-13"],"severity":"low","category":"design",
"title":"The drop at wall-13 has no shadow on the landing",
"text":"wall-13 is the edge of a drop of about 5 yalm, from the top step (3.1) to the landing (-2.0), but the landing's floor north of it has no shadow, unlike the sides of the same stairs in the corridor. H-06 asks for a soft shadow at the foot of every drop. A likely cause: the height map shows the ceiling's edge over the landing there (about 2 to 3 yalm), not its floor. Right: the usual soft shadow north of the line, about 32 px deep."}]
json.dump(d,open(p,'w'),indent=1)

import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="F001 is fixed: the arrows are gone and both ledges run whole from wall to wall. New, for compose: the two ledges have no shadow on their lower side. Nothing is left for the roles."
d['changes']=[{"id":"F001","status":"fixed","why":"climb.west and climb.east are gone; ledge-tc9130 and ledge-1 are in full ink from wall to wall."}]
d['new']=[{"role":"compose","cell":"G-9/a3","box":[832,1124,944,1220],"ids":["ledge-tc9130","ledge-1"],"severity":"medium","category":"missing",
"title":"No shadow at the foot of the two climbing walls",
"text":"H-06 wants a soft shadow on the lower ground along the foot of every drop. ledge-tc9130 (y 1156) and ledge-1 (y 1219) each stand on a drop of about 10 yalm, the lower floor in the north, but the ground north of them has the plain floor colour, and the group shading.gen.drops in map.svg is empty. Both are plain rm-s-wall lines on the walls layer, as they should be. Without the shadow nothing shows which side is the high one. Right: a shadow north of each line that fades out within about 32 px. It was so in r0 as well and was missed there. Also in: G-10."}]
json.dump(d,open(p,'w'),indent=1)

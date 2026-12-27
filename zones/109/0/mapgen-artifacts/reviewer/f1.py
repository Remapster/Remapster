import json
p='out/review-delta.json'; d=json.load(open(p))
d['new'].append({"role":"cartographer","cell":"G-9/a2","box":[834,1130,852,1150],"ids":["wall-t6f5a0"],"severity":"medium","category":"readability","title":"The mound wall-t6f5a0 seems to plug the mouth of the western way",
"text":"The small mound stands right in the mouth where the narrow way from the north opens into the marsh. Between its ink and the bank only about 2 px stay free on the northwest side and about 1 to 2 px on the east side, so at normal size the way looks shut. The texture shows open mud on both sides, and people walk past. The mound is only about 7 px wide, and the game map does not draw it. Right: the way reads as open here. Leave out this one mound (W-08, small free-standing things); the other mounds stay as they are, and the bank lines too."})
d['coverage']['G-9']="the narrow way itself is open, but the mound wall-t6f5a0 nearly fills its mouth: finding. The rest is clean"
json.dump(d,open(p,'w'),indent=1)

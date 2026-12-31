import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five floating grounds are true in shape and closed all round. The small ruins now read as open, and the south-east ground shows its columns. Only a few columns on the south ground are still missing."
d['coverage'].update({"I-11":"unchanged: walls, pillars and rim are right; two tall columns in the east lobe are missing (new finding)","H-12":"unchanged: west edge, notch and wall-13 are right; the column at 1046,1542 is missing (new finding at I-11)","I-12":"unchanged: arcade, brick corner and rim are right; the column at 1123,1517 is missing (new finding at I-11)"})
d['changes']=[
{"id":"F001","status":"fixed","why":"All five small ruins are four corner pillars with their diagonal walls, open on all four sides, with the ground's colour inside, and all alike."},
{"id":"F002","status":"fixed","why":"All 13 columns are drawn at the rings of the height map, as pillar-13 to pillar-25. pillar-9 and pillar-10 rightly stay: seen in 3D, a tall column stands at each, so my text was wrong on those two."}]
d['new']=[{"role":"decorator","cell":"I-11/c3","box":[1040,1420,1190,1625],"ids":["pillar-8"],"severity":"low","category":"missing",
"title":"Five tall columns of the south ground are missing",
"text":"The answer to your handoff south-columns: yes, draw them, so that one kind of thing looks alike on all grounds (Z-01). All five stand as tall columns in the 3D view: (1162,1427) and (1181,1427), seen from 1172,1450 looking north; (1123,1517), seen from 1085,1560; (1046,1542) and (1066,1619), seen from 1050,1645. Right would be the same small square as pillar-8 and pillar-13 at each. Also in: H-12, I-12, H-13."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Review r0,","# Review r1,")
r=r.replace("All open. Raised: missing columns.","All open. r1: walked again, the 15 columns leave the ways free.")
r=r.replace("- Into the small ruins: raised, all five look shut.","- Into the small ruins: r1: walked again, all five read as open.\n- South ground, r1: five tall columns are missing (raised, low).")
r=r.replace("- Not all thirteen column places were looked at in 3D, only two for sure.","- The decorator looked at all 13 new column places in 3D; I compared them with the height map and saw only some in 3D.\n- The south end of wall-9 (J-8) is cut off square since pillar-24 stands 8 px below it. Too small to raise.")
open('out/report.md','w').write(r)

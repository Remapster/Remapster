import json
c={"G-10":"unchanged; west wall and pillar ring closed and clean",
"H-10":"one Tahrongi Canyon, clear between the pillars, its leader clear of the pillar and the steps",
"I-10":"unchanged but for the label's id; its end stands clear of the pillars and the east wall",
"G-11":"unchanged; west wall clean",
"H-11":"one leader from the middle of the disc, over the platform's ledge only; the second one is gone",
"I-11":"the second name and its leader through the wall are gone; east wall closed and clean",
"G-12":"unchanged; wall closed and joined","H-12":"unchanged; wall closed behind the platform","I-12":"unchanged; wall closed and joined"}
json.dump({"format":"remapster-review-delta/1","summary":"The map is clean: Tahrongi Canyon now stands once, with one leader to the teleport on the south platform. Ways, walls, stairs and heights agree with the data, and nothing is open.",
"remarks":{},"coverage":c,"new":[],"changes":[{"id":"F001","status":"fixed","why":"The finished map has the name once, at about (1052,1300), with one leader to the disc that crosses only ledge-tacde2. Nothing crosses the east wall any more."}]},open('out/review-delta.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("# Review r0 of","# Review r1 of").replace("One finding: Tahrongi Canyon is named twice (decorator, medium). All 19 cells were looked at.","No finding is open. F001 (Tahrongi Canyon named twice) is fixed. r0 looked at all 19 cells, r1 at the 9 round the change.")
s=s.replace("Raised: the second Tahrongi Canyon and its leader through the east wall.","Raised in r0 and fixed in r1: the second Tahrongi Canyon and its leader through the east wall (F001). Walked again in r1 from the platform through the hall: one name, one leader.")
open(p,'w').write(s)

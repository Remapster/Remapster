import json,os
r=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p=r+"/out/review-delta.json"; d=json.load(open(p))
d["summary"]="All four findings of the last review are put right. The way to the Residential Area now reads as open under its arch, and the gate wall and terrace before it have their true shape. I found nothing new; the map is ready for the editors."
d["coverage"].update({"J-12":"unchanged and right: river between both banks","K-12":"unchanged and right: river fades out, the way ends open"})
d["changes"]=[
{"id":"F001","status":"fixed","why":"the arch is a thinner, lighter line, whole and in its place; the way reads open between its two full walls, and reach finds the exit"},
{"id":"F002","status":"fixed","why":"the upright stands at x 768 and crosses the street's edge once, away from both corners; the dot is still in the middle of the house"},
{"id":"F003","status":"fixed","why":"the third east tower stands at (1564, 1355) like the others, and the free part of the west one ends at the bank"},
{"id":"F004","status":"fixed","why":"both ledges swing back in their bay down to y 1410 and come forward to the stairs, as in the data and on the game map"}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
q=r+"/out/report.md"; t=open(q).read()
i=t.index("## Unsure"); t=t[i:]
a=t.index("- **The arch.**"); b=t.index("- **Floor colour")
t=t[:a]+"- **The arch.** The game map draws it as strong as the walls. Ours is now lighter, so that the way reads open (F001). If the editors want it dark, that is theirs to say.\n"+t[b:]
open(q,"w").write("# Review r1 of 94/1, Windurst Waters [S]\n\nThe 25 cells of this review looked at. F001 to F004 are fixed, nothing new found.\n\n"+t)

import json
json.dump([{"id":"F003","reply":"fixed","text":"Three stair lines lie in the stairwell wall-33, west to east from x 952 to 965, at y 1242, 1246 and 1250, 4 px apart like stair-nw-1 to stair-nw-3. Checked in 3D from inside the stairway of 190/2: it climbs north, so the top step is at the open north end.","changed":["stair-south-1","stair-south-2","stair-south-3"]}],open("out/replies.json","w"),indent=2)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="platform-no-label":
        e["text"]="The stairs down to map 190/2 have no label: the game map prints none, and E-04 says that nothing on a map tells which map a passage leads to. The cartographer's handoff platform-to-190-2 says a label belongs here; E-04 goes before that."
h.append({"id":"stairs-to-190-2","for":["reviewer"],"text":"The texture of 190/1 shows a closed platform here. The stair lines in it are drawn on purpose (F003), from the stairway of 190/2, which comes up right under it and climbs north.","applies_to":{"box":[945,1233,972,1260]}})
json.dump(h,open("out/handoff.json","w"),indent=2)
r=open("out/report.md").read()
r=r.replace("No feedback and no findings.","No feedback, one finding.\n\n## This round\n\n- **F003, fixed**: the stairs down to map 190/2 are drawn, three lines in the stairwell on the platform in the south court. The rest of the decor and the labels are as in the last run.")
r=r.replace("- The platform over the way to map 190/2 has nothing that explains it (E-04).","- The stairs to map 190/2 have no label (E-04, under discussion). The game's texture shows a closed platform there.")
open("out/report.md","w").write(r)

import json
json.dump([
{"id":"F001","reply":"fixed","text":"Both stretches now run along the middle of the bone, measured in the spine trim: ledge-tea00a at y 944 to 952 from x 626 to 765, ledge-t27b09 at y 1010 from x 1092 to 1262. The parts that leave the bone to the south are as they were, and ledge-t4c735 starts on ledge-t27b09 at (1172, 1010).","changed":["ledge-tea00a","ledge-t27b09","ledge-t4c735"]},
{"id":"F003","reply":"fixed","text":"ledge-6 is taken out.","changed":["ledge-6"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='spine-floor':
        e['text']="Drogaroga's Spine is not drawn here: the floor runs on under it, so it can lie over it as one landmark from about (576, 936) to (1440, 1008). Under the bone two ledges run along its middle on purpose, x 626 to 765 and x 1092 to 1262, 4 to 8 px south of the real upper edge of the cliff, so that the bone covers them (F001). At both ends the bone lies on the ground and people walk round it."
    if e['id']=='road-banks': e['text']+=" The bank at (819, 967), which the Spine crosses, is left out (F003)."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Meriphataud Mountains, round r0\n\nNo findings and no feedback were open.\n","# Meriphataud Mountains, round r1\n\n**Findings**\n- F001: the two ledges under Drogaroga's Spine now run along the middle of the bone, so that it covers them. They lie 4 to 8 px south of the real edge there.\n- F003: the road bank `ledge-6` is taken out.\n")
r=r.replace("one ledge each, at the upper edge.","one ledge each, at the upper edge, except under the bone (F001).")
open('out/report.md','w').write(r)

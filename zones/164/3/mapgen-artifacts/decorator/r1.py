import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='west-passage-dashed']
for e in h:
    if e['id']=='added-landmarks':
        e['text']="The furnace and four pillars in the upper hall, the crates on the south stage and the ladder at the cave's platform are in the data but not on the game map. Furnace: the one thing to find one's way by in the hall. Crates: they explain the short ledge beside them. Pillars and ladder: asked for in F006 and F007, to match 164/2."
h=[e for e in h if e['id']!='ladder-style']
h.append({"id":"ladder-style","for":["reviewer"],"text":"ladder-platform is drawn without sight of the one on 164/2, which is not in this folder: two rails 3 px apart each way, 8 px out each way, two rungs, rm-s-decoration. The real ladder stands nearly upright, so its length on the map is a sign, not a measure. If 164/2 differs, its size and class are needed here.","applies_to":{"feature":"ladder-platform"}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"The crates' north-east side is moved south-west and set parallel to ledge-10, about 5 px from its middle line, which leaves some 2 px of clear floor. The south-west side moved by at most 1 px. The crates stay on the stage.","changed":["south-crates"]},
{"id":"F006","reply":"fixed","text":"Four 4 px squares in rm-f-ink_deco, centred on (1176, 850), (1192, 850), (1176, 866) and (1192, 866), as the texture shows them.","changed":["pillar-1","pillar-2","pillar-3","pillar-4"]},
{"id":"F007","reply":"partly","text":"A ladder is drawn at the platform's south-east side, beside the notch. In the texture and in 3D it stands at about (1047, 880), not (1050, 878). Its style and size are my own choice: the drawing of 164/2 is not in my folder, so I could not compare the two. Please check it against ladder-platform there; if it differs, send me its path data and class.","changed":["ladder-platform"]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0","rounds r0 and r1").replace("No feedback, remarks or findings were open.","""## Round r1

- F003: fixed. A clear strip of floor lies between the south crates and the ledge.
- F006: fixed. The hall has its four pillars.
- F007: partly. The ladder is there, but I could not see the one on 164/2 to match its style and size.
- The changed floorplan touched nothing of mine.

## The map""")
r=r.replace(", the ladder at the cave's platform, the pillars of the hall","")
r=r.replace("- The furnace, the crates and","- Whether the ladder looks like the one on 164/2.\n- The furnace, the crates and")
r="\n".join(l for l in r.splitlines() if not l.startswith("- The two ways to 164/2"))+"\n"
open('out/report.md','w').write(r)

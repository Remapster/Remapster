import json
t=[f'{a}.tread-{i}' for a in('north-stairs','south-stairs') for i in range(1,7)]
json.dump([
{"id":"F001","reply":"fixed","text":"The three platforms now have the thin brown line rm-s-decoration and no fill, so the floor under them shows inside in its own colour. I set no rm-f-floor_built, as floor classes are not the decorator's; it looks the same. The discs and the four pillars are as they were.","changed":["centre-hall.platform","north-east-hall.platform","south-west-hall.platform"]},
{"id":"F003","reply":"fixed","text":"All twelve lines are now 14 px long, x 1017 to 1031, about the middle of the corridor at x 1024. Their number and spacing are as they were.","changed":t}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='platforms-drawn': e['text']+=" They have no fill, so the floor shows inside."
    if e['id']=='stairs-drawn': e['text']+=" The lines are 14 px long, as wide as the steps in the texture, not as the corridor (F003)."
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','a').write("""
## Round r1

- F001: fixed. The three platforms have a thin brown line and no fill, so that they read as floor.
- F003: fixed. The lines of both stairs are 14 px long, about the middle of the corridor.
- The doorways in the drawing are wider now; nothing of the decor touches them.
""")

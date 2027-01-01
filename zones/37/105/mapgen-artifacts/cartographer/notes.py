import json
from pathlib import Path
o=Path(__file__).resolve().parent.parent/'out'
h=json.loads((o/'handoff.json').read_text())
n=0
for e in h:
    if e['id']=='south-panels-west':
        e['text']="The floor south of the two square pillars is cut off on purpose: the pillars (SW and SE) are solid from the outer wall to the rim of the shaft, so nobody walks there. The panels are sloping feet of the walls. Drawn as a part nobody reaches (F-03): plain floor, and its outer wall, wall-105, at half strength. The rim of the shaft, wall-102, keeps its full strength, as it is the edge of the pit too."; n+=1
    if e['id']=='south-panels-east':
        e['text']="As south-panels-west, in the east tower: the pale wall is wall-205, the rim wall-202."; n+=1
assert n==2
(o/'handoff.json').write_text(json.dumps(h,indent=2,ensure_ascii=False,sort_keys=True)+'\n')
(o/'replies.json').write_text(json.dumps([{"id":"F002","reply":"fixed","text":"The stretch of wall round each south panel is a piece of its own with data-unreached=\"1\": wall-105 in the west tower, wall-205 in the east, on the points you gave. wall-101 and wall-201 keep the rest, now in two strokes each that end on the rim of the shaft. The floor and the rims (wall-102, wall-202) are unchanged. In the preview both panels are pale and the rest has full strength.","changed":["wall-101","wall-105","wall-201","wall-205"]}],indent=2)+'\n')
p=o/'report.md'; s=p.read_text()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("First drawing. No feedback, no findings and no game map, so shapes","""Run for the regeneration ticket of 2026-12-31. The drawing is the last run's, with one change.

## Changed in this run
- ticket-2026-12-31 and F002, done: the floor pieces south of the square pillars are a part nobody reaches (F-03). The wall round each is a piece of its own at half strength, wall-105 in the west tower and wall-205 in the east. The rest of the outer walls, the rims of the shafts and all floors are as they were.
- The handoffs south-panels-west and south-panels-east say so now.

## Sources
There is no game map, so shapes""")
r("South of them they are cut off. All are drawn as floor, with full lines." if "South of them they are cut off. All" in s else "south of them they are cut off. All are drawn as floor, with full lines.","south of them they are cut off and have pale lines. All are drawn as floor.")
p.write_text(s)

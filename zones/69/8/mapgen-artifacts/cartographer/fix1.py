p='scratch/build.py';s=open(p).read()
a="# upper halls: the rims"
assert s.count(a)==1
s=s.replace(a,"""# ledges across the ways, along the top edge
w('ledge-t9f32e','middle-halls','1000,995 1006,998 1014,1000 1021,998 1034,998 1042,997 1049,998 1055,996')
w('ledge-t6baec','east-halls','1186,1046 1191,1050 1199,1051 1206,1049 1225,1049 1232,1051 1241,1051')
w('ledge-1','north-ring','1003,785 1002,793 1003,798 1002,804 1002,815')
w('ledge-2','east-halls','1319,911 1320,919 1323,926 1322,936 1321,943')
"""+a)
open(p,'w').write(s)
import json
h=json.load(open('out/handoff.json'))
new=[
("ledge-middle-hall",["decorator","reviewer"],"ledge-t9f32e, a rock face of about 4 yalm from wall to wall. Low side: north (23 yalm); high side: south (27 yalm).",[996,992,1056,1002]),
("ledge-east-hall",["decorator","reviewer"],"ledge-t6baec, a rock face of 3 to 4 yalm from wall to wall. Low side: south (-4 to -5 yalm); high side: north (about -1 yalm).",[1184,1044,1243,1054]),
("ledge-north-tunnel",["decorator","reviewer"],"ledge-1, a rock face of about 3.5 yalm from wall to wall. Low side: west (27.5 yalm); high side: east (31 yalm).",[998,784,1006,816]),
("ledge-north-east-tunnel",["decorator","reviewer"],"ledge-2, a rock face of about 3.5 yalm from wall to wall. Low side: west (-0.5 yalm); high side: east (3 yalm), towards 69/9.",[1316,910,1326,945]),
("ledges-one-way",["decorator","reviewer"],"By height all four ledges can only be dropped down, from the high side to the low one. The walkable floor of the data runs on over them as one piece, so whether people get up is not proven either way.",[980,784,1326,1054]),
]
new=[dict(zip(("id","for","text"),n[:3]),applies_to={"box":n[3]}) for n in new]
out=[]
for e in h:
    out+= new if e['id']=='low-steps' else [e]
json.dump(out,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right: I took the rise between two samples for the whole face. Profiles and 3D views show upright rock faces of 3 to 4 yalm at all four. Each now has a natural ledge line along its top edge, ending on the wall at both sides. Differences of a few px from your end points: the north tunnel's line starts at (1003, 785), where the wall has a corner, and the east hall's at (1186, 1046) and ends at (1241, 1051). The handoff low-steps is gone; four new entries say which side is low. I sampled the middle of the other ways for rises within 2 yalm and found no further face across a way.","changed":["ledge-t9f32e","ledge-t6baec","ledge-1","ledge-2"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 69/8, r1

## Finding F001: fixed
Four rock faces of 3 to 4 yalm cross the ways from wall to wall. In r0 I left them without a line, because I took the rise between two samples for the whole face. Each now has a ledge along its top edge:

| ledge | where | low side |
|---|---|---|
| ledge-t9f32e | middle hall, v 998 | north |
| ledge-t6baec | east hall, v 1050 | south |
| ledge-1 | north tunnel, u 1002 | west |
| ledge-2 | north-east tunnel, u 1322 | west |

I sampled heights along the middle of the other ways, looking for rises within about 2 yalm. There are ramps, but no further face across a way.

## As in r0
- All walls and floors are natural ground, from the traced lines, simplified and joined.
- The four upper halls are on floor-L1 over the lower halls. The lower walls are dashed at the four tunnel mouths, where they part from the upper rims.
- Each upper hall has its hole down to the lower hall. The game map leaves them out.
- The passages to 69/5 and 69/9 are open and run on a short way.
- Left out on purpose: the remains of the ice gates, the waterfall, the ice pillar in the south-east lower hall, the stalagmites, and lower walls within a few px of an upper rim.

## Unsure
- Whether people can climb the four ledges in the game. By height they cannot; the walkable floor of the data runs on over them.
- Whether the dashed lines at the tunnel mouths could be read as closings. They are true to the data.
- The ways past both passages are dashed because of their ice gates. For 69/5 I set that by hand.
''')

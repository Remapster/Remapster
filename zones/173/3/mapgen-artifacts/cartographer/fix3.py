s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("upper=Polygon(A1","col=[P('1239,872 1243,871 1246,875 1245,880 1242,882 1238,880 1236,876 1239,872'),P('1316,1039 1320,1039 1323,1042 1322,1047 1318,1049 1314,1046 1314,1042 1316,1039')]\nupper=Polygon(A1")
r("for q in pits[:2]]))","for q in pits[:2]+col[:1]]))")
r("for q in pits[2:]]))","for q in pits[2:]+col[1:]]))")
r("wall('ledge-2',pits[1][:7])","wall('ledge-2',pits[1][:7]),wall('wall-15',col[0])")
r("wall('ledge-5',P('1321,1050 1325,1042 ","wall('wall-16',col[1]),wall('ledge-5',P('1323,1042 ")
open('scratch/draw.py','w').write(s)
import json
json.dump([{"id":"F001","reply":"fixed","text":"Both rock columns now have a small closed uneven outline (rm-s-wall) with no floor inside: wall-15 at (1241,877) in the upper tunnel, the way open on both sides, and wall-16 at (1318,1043) in the lower tunnel. The west end of ledge-5 now ends on wall-16.","changed":["wall-15","wall-16","floor-1","floor-2","ledge-5"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='shelves': x['text']="Two short lines in the lower tunnel are the front edges of raised coral shelves, 1.3 to 1.5 yalm over the floor. The southern one starts at the rock column at (1318,1043); the other ends stay open on purpose: the rock slopes up beside them. The game's map leaves them out."
h.append({"id":"columns","for":["decorator","reviewer"],"text":"The two small closed outlines at (1241,877) and (1318,1043) are rock columns that go up to the ceiling. They are holes in the floor on purpose: solid rock, no water and no pit. The game's map draws neither.","applies_to":{"box":[1234,869,1325,1051]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read()
b=n; n=n.replace(" two rock pillars at (1241,877) and (1318,1043),",""); assert n!=b
n+="\n## Round 2\n\n- F001: the two rock columns at (1241,877) and (1318,1043) are drawn as small closed outlines with no floor inside. The shelf line `ledge-5` now ends on the second one.\n"
open('out/notes.md','w').write(n)

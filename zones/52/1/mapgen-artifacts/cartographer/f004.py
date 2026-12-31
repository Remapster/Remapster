import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('id="floor-4" data-layer="floor-L0" class="rm-f-paper"','id="floor-4" data-layer="floor-L0" class="rm-f-floor_field"')
r('id="wall-1" data-layer="walls" class="rm-s-trail"','id="wall-1" data-layer="walls" class="rm-s-wall"')
r('id="wall-2" data-layer="walls" class="rm-s-trail" d="M1191,1035 L1167,1035"','id="wall-2" data-layer="walls" class="rm-s-wall" d="M1191,1035 L1167,1035 L1168,1030"')
r('<path id="wall-3" data-layer="walls" class="rm-s-trail" d="M1167,1035 L1168,1030"/>\n','')
r('data-name="Hidden Way"','data-name="Way East"')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hidden-way-east': e['text']="The way to the east watchtower leaves the field at (1167,1041) through an open cutting between two rock banks. It is plain floor with plain walls (F004), no longer a covered way. The game map lets it fade out near (1204,1050) and shows no join, but people walk through. Bushes stand at its west mouth: keep trees and bushes off the way itself."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"fixed","text":"You are right: both 3D views show sky over a cutting between two banks. floor-4 is natural floor now, wall-1 and wall-2 are plain natural walls, and wall-3 is joined into wall-2. The course is the same and both ends are open. The handoff hidden-way-east says so too.","changed":["floor-4","wall-1","wall-2","wall-3"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; t=open(p).read()
a="- The caves and the way to the east watchtower are covered ways."; assert a in t
t=t.replace(a,"- The four caves are covered ways.")
t+='''
# Round r1

- F004, fixed. The way to the east watchtower at (1167-1191,1035-1047) is an open cutting. It has natural floor and plain walls now, in place of paper and dashes. Its course is the same.
'''
open(p,'w').write(t)

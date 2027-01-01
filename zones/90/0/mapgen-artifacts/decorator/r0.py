import json,re
from shapely.geometry import LineString
c=LineString([(825,1316),(822,1325),(817,1340),(816,1350),(815,1360)])
q=[]
for x,y in c.buffer(4,quad_segs=2).simplify(.4).exterior.coords[:-1]:
    t=(round(x),round(y))
    if not q or q[-1]!=t:q.append(t)
road='<path id="road.southwest-bay" data-layer="decorations" class="rm-f-road" d="M'+' L'.join('%d,%d'%t for t in q)+' Z"/>'
s=open('out/decor.svg').read()
if 'road.southwest-bay' not in s:
    s=s.replace('<path id="water.hoaxmarsh" ',road+'\n<path id="water.hoaxmarsh" ',1)
C='<circle id="boulder.north-way-%d" data-layer="decorations" class="rm-f-rock rm-s-decoration" cx="%s" cy="%s" r="%s"/>'
for n,x,y,r in [(1,998,657.5,2.5),(2,1002,658.5,1.5)]:
    s,k=re.subn(r'<circle id="boulder\.north-way-%d"[^>]*/>'%n,C%(n,x,y,r),s);assert k==1
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json'))
old=[l for l in d['labels'] if l['id']=='teleport.maw_present_left:90']
d['labels']=[l for l in d['labels'] if l['id']!='teleport.maw_present_left:90']
for l in d['labels']:
    if l['id']=='teleport.maw_past_left:109' and old:
        l['leader']=old[0]['leader']
        l['note']+="; 87 px from the maw, so it has the leader of the original's maw name, led east of the name Luremarsh"
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
print(road)

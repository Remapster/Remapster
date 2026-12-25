import json
p='out/drawing.svg'; s=open(p).read()
for a,b in [('M986,768 L986,730 L1126,730 L1126,915 L1190','M986,780 L986,730 L1126,730 L1126,915 L1190'),
 ('L998,742 L998,768 Z','L998,742 L998,780 Z'),
 ('d="M986,768 L986,730 L1126,730 L1126,915"','d="M986,780 L986,730 L1126,730 L1126,915"'),
 ('d="M998,768 L998,742','d="M998,780 L998,742'),
 ('M986,768 L998,768 L998,804 L986,804 Z','M986,780 L998,780 L998,816 L986,816 Z')]:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-passage-open': e['meant']=True; e['applies_to']={"box":[984,766,1000,818]}
json.dump(h,open(p,'w'),indent=1)
p='out/replies.json'; h=json.load(open(p))
h[0]['text']+=" So the map's own floor and walls run to y 780 and the 36 px of way start there."
h[0]['changed']+=["floor-1","wall-t1feae","wall-t3dcdf"]
json.dump(h,open(p,'w'),indent=1)

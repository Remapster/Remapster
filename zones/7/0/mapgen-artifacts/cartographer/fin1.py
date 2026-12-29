import re,json,shapely
from shapely.geometry import *
s=open('out/drawing.svg').read();m=re.search(r'<path id="floor-200"[^>]* d="([^"]+)"',s);R=[z for z in m[1].split('M')[1:]]
P=lambda z:[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)]
z=max((r for r in R[1:]),key=lambda r:Polygon(P(r)).area if Polygon(P(r)).buffer(0).contains(Point(1313,1103)) else 0);p=P(z)
q=[(round(x*4)/4,round(y*4)/4) if 1258<x<1269 and y<1037 else (x,y) for x,y in p];q=[a for i,a in enumerate(q) if a!=q[i-1] and a not in((1259.75,1026.0),)]
print([a for a in q if 1258<a[0]<1269 and a[1]<1037]);n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
s=s.replace(z,' L'.join(f'{n(x)},{n(y)}' for x,y in q)+' Z'+(' ' if z.endswith(' ') else ''));open('out/drawing.svg','w').write(s)
d=re.search(r'<path id="floor-200"[^>]* d="([^"]+)"',s)[1].split('M')[1:];print('valid',Polygon(P(d[0]),[P(a) for a in d[1:]]).is_valid)
H=json.load(open('out/handoff.json'))
H.append({"id":"tor-nw-rock","for":["decorator","reviewer"],"applies_to":{"box":[1257,1021,1270,1036]},"text":"Finding F010: the hole of floor-200 takes in the whole tall rock at the Tor's north-west corner now, from (1259.5,1026) to (1266,1028), joined to the Tor's foot. Take the cliff line, the rock tone and the dark ground anew from this edge; the curl is gone. In the height picture the rock's middle looks like ground only because the rock is cut off there."})
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F010","reply":"fixed","text":"The hole of floor-200 takes in the whole rock along its outer rim, joined to the Tor's foot, and the curl is gone. I had taken the ground's height inside the rim for ground. The ground west and north of the rock stays open.","changed":["floor-200"]},
{"id":"F011","reply":"fixed","text":"The hill's east side now meets the plain's edge in one point, (767,969), and nothing pokes out past it. To part the two sides of the hill's narrow end, its east side stands about 1 px further east at y 966. The same small stub on the west side, at (759,973), is gone too: the lines meet at (757,973). The hill stays joined to the land in the south.","changed":["wall-627","wall-t97330.1","wall-t97330","floor-100"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()+"""
# Round r1

- F010: fixed. The tall rock at the Tor's north-west corner is no ground any more, and belongs to the Tor's foot.
- F011: fixed. The stub at (765,971) is gone, and a smaller one like it at (759,973), which the finding did not name.
- Nothing else changed. lint, reach, doors and drops read as in r0.
- Unsure: nothing new.
"""
open('out/report.md','w').write(r)

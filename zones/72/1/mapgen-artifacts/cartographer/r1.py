import json
p='out/drawing.svg';s=open(p).read()
a="M996,1130 L999,1128 L999,1125 L996,1123 L993,1125 L993,1128 Z"
b="M1055,1128 L1055,1125 L1052,1123 L1049,1125 L1049,1128 L1052,1130 Z"
ra="M996,1130 L993,1128 L993,1125 L996,1123 L999,1125 L999,1128 Z"
rb="M1052,1130 L1049,1128 L1049,1125 L1052,1123 L1055,1125 L1055,1128 Z"
# the outer floor runs anticlockwise or clockwise: pick the opposite winding for the holes
import re
o=re.search(r'id="floor-1".*? d="([^"]*)"',s).group(1)
def area(d):
    n=[tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',d)]
    return sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(n,n[1:]+n[:1]))
h=[q if area(q)*area(o)<0 else r for q,r in((a,ra),(b,rb))]
assert all(area(q)*area(o)<0 for q in h)
s=s.replace(o,o+' '+' '.join(h))
i=s.index('/>',s.index('id="wall-t9d5eb"'))+3
s=s[:i]+''.join(f'<path id="{k}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n' for k,d in(("wall-t7c7a7",a),("wall-t114b5",b)))+s[i:]
open(p,'w').write(s)
p='out/handoff.json';d=json.load(open(p))
for e in d:
    if e['id']=='terrace-arcade': e['text']="The terrace ends in the arc of the arcade, as on the game map and where the walkable floor ends. The balcony outside it has no walkable floor and is left out; the piers have no lines."
d.append({"id":"terrace-pillars","for":["decorator","reviewer"],"text":"The two free pillars on the south terrace, at (996,1126) and (1052,1126), are now closed wall outlines in the drawing (wall-t7c7a7, wall-t114b5), for F005. F001 asks the decorator for circles at the same two spots: please do not draw them a second time. The half pillars in the side walls at (972,1120) and (1080,1120) stay left out.","applies_to":{"box":[990,1120,1058,1133]}})
json.dump(d,open(p,'w'),indent=1)
json.dump([{"id":"F005","reply":"fixed","text":"Both pillars are drawn as small closed rm-s-wall_built outlines on their traced lines, at (996,1126) and (1052,1126), and the floor is cut out inside them. F001 asks the decorator for circles at the same spots; the handoff terrace-pillars says not to draw them twice.","changed":["wall-t7c7a7","wall-t114b5","floor-1"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';r=open(p).read()
r=r.replace("the piers and pillars, the closed","the piers, the half pillars in the terrace's side walls, the closed")
r+="""
# Round r1

- F005: fixed. The two free pillars on the south terrace have closed outlines, on their traced lines. Nothing else in the drawing changed.
- F001 asks the decorator to draw the same two pillars. The handoff asks that they are not drawn twice.
"""
open(p,'w').write(r)

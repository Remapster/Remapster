import re,json
s=open('out/drawing.svg').read()
def dd(m):
    p=m.group(2).split(' L'); q=[p[0]]
    for x in p[1:]:
        if x!=q[-1].lstrip('M'): q.append(x)
    return m.group(1)+' L'.join(q)+'"'
out=[]
for l in s.split('\n'):
    if l.startswith('<path') and 'class="rm-s-water_edge"' in l:
        l=re.sub(r'( d=")([^"]+)"',dd,l.replace('rm-s-water_edge','rm-s-wall'))
    if re.match(r'<path id="floor-[234]"',l): l=l.replace('/>',' data-covered="yes"/>')
    out.append(l)
s='\n'.join(out)
W=["M762,1110 L762,1116","M762,1128 L762,1124","M855,1222 L860,1222","M872,1222 L868,1222"]
new='\n'.join(f'<path id="wall-{75+i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>' for i,d in enumerate(W))
assert 'wall-75"' not in s
i=s.index('</g>',s.index('<g id="tunnels"')); s=s[:i]+new+'\n'+s[i:]
open('out/drawing.svg','w').write(s)
rim=["wall-42","wall-43","wall-44","wall-45","wall-46","wall-47","wall-48","wall-t78abc.1","wall-50","wall-51","wall-52","wall-53","wall-54","wall-t82dbf.1"]
json.dump([
{"id":"F006","reply":"fixed","text":"All fourteen rims are rm-s-wall now; their course is the same.","changed":rim},
{"id":"F007","reply":"fixed","text":"The floor of all three ways past has data-covered=\"yes\", and their sides are dashed in the preview.","changed":["floor-2","floor-3","floor-4"]},
{"id":"F008","reply":"fixed","text":"Two short built walls stand at each of the doors _jk8 and _jk9 and leave an opening of 8 px. The open gate at (736, 1088) has a frame of the same kind, about 7 px wide inside, in a tunnel of about 12 px. It is not in the list of doors and the finding does not name it, so I left it as it is; say if it is to have the two walls too.","changed":["wall-75","wall-76","wall-77","wall-78"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='pools': e['text']="The pools are cut out of the floor and their rims are drawn already, as natural walls at about half the height of the bank, because the ground drops about 3 yalms there. Fill them with water up to these lines and add no second edge. The parts under the two rope bridges have no line, as the banks are left out under a narrow bridge."
h=[e for e in h if e['id']!='open-gate']+[{"id":"open-gate","for":["reviewer"],"text":"The open gate at (736, 1088) has a frame like those of the doors _jk8 and _jk9, but it is no door in the data. The tunnel runs through it without the two short walls.","applies_to":{"box":[726,1080,746,1096]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("They are drawn as thin water edges, not as ledges, so that the banks stand out.","They were thin water edges in r0 and r1, and are walls since r2 (F006).")
r+="""
# Round r2

- F006: the rims of the pools are natural walls, as on the other maps of the zone.
- F007: the three ways past are marked as covered, so their sides are dashed.
- F008: the doors _jk8 and _jk9 have a doorway of 8 px between two short built walls.
- Unsure: the open gate at (736, 1088) has a frame of the same kind but is no door in the data. It is left as it was.
"""
open('out/report.md','w').write(r)

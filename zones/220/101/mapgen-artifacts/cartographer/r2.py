import json,re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="floor-2"[^>]*/>\n','',s); assert n==1
a='d="M855,728 L1070,728 L1070,875 L1196'; b='id="wall-tef87f"'
assert s.count(b)==1 and s.count(b+' class="rm-s-wall_built" data-layer="walls" '+a)==1
s=s.replace(b+' class="rm-s-wall_built" data-layer="walls" '+a, b+' class="rm-s-wall_built" data-layer="walls" '+a.replace('M855,728','M855,810 L855,728'))
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='west-passage':
        e['id']='west-door-shut'
        e['text']="The northern way ends at x 855 with a wall, on purpose: a heavy shut door fills its whole width there, and outside the hull is only open air. The brief lists a passage to the Main Deck at (824, 770), and svgq reach may name it: there is none, so no opening, arrow or link belongs here."
        e['meant']=True
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"Seen the same in mg view from both sides: a shut door across the whole width, and only open air behind it. floor-2 is taken out, and wall-tef87f now runs on along x 855 from (855,728) to (855,810), where it joins wall-t4538f. The handoff entry about an open west passage is replaced.","changed":["floor-2","wall-tef87f"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s+='''
## Round r2

- F003, fixed: the northern way is closed at its west end, x 855, with a built wall, and the floor past it is taken out. In 3D a shut door fills the way and there is only open air behind it. This replaces what r0 says above about an open west passage.
- The brief still lists a passage to the Main Deck there. It is a wrong entry in the data, so a check may name it.
- F002 is compose's and still open: the ways past the stairs are unchanged.
'''
open(p,'w').write(s)

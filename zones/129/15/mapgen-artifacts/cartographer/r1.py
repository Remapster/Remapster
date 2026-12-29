import re,json
s=open('out/drawing.svg').read()
s,n=re.subn(r'<path id="wall-[23]"[^>]*/>\n','',s); assert n==2
m=re.search(r'<path id="floor-1"[^>]* d="([^"]*)"',s); parts=m[1].split(' Z'); print(len(parts),[p[:40] for p in parts])
print('1109,1173' in m[1], '1111,1179' in m[1])
s=s.replace(m[1],parts[0]+' Z')
s=s.replace('1109,1173 L1111,1179 L1115,1187 L1107,1181 L1103,1174','1110,1173 L1113,1180 L1106,1183 L1103,1174'); assert '1106,1183' in s
sp='1105,1000 1107,988 1106,978 1101,972 1093,968 1084,967 1077,970 1072,976 1071,986 1073,996 1079,1003 1088,1005 1093,1001 1096,994 1096,986 1092,982 1086,982'.split()
s=s.replace('</svg>',f'<g id="mound" data-name="Spiral mound">\n<path id="ledge-20" class="rm-s-wall" data-layer="walls" d="M{" L".join(sp)}"/>\n</g>\n</svg>')
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
  if e['id']=='mound': e['text']="The round, stepped mound, up to 5 yalms high, has a ledge along the top of its steep outer side, winding in to the middle. It is open at the south, near (1100, 1004), where people walk up. The line needs no decoration beside it."
  if e['id']=='rocks': e['text']="All free-standing rocks, the two of 10 yalms at (1143, 1031) and (1015, 1271) too, are left out of the walls, as on the other maps. A large shell lies on the north terrace at about (1158, 934)."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The pit now has a short blunt end across the neck, from (1113, 1180) to (1106, 1183). The tip is gone.","changed":["wall-103"]},
{"id":"F002","reply":"fixed","text":"Added a ledge along the top of the outer side, winding in to the middle, open at the south near (1100, 1004) where the rise is walked up. I cannot see maps 3 and 13 from here, so the line follows the heights of this map; please compare it with theirs.","changed":["ledge-20"]},
{"id":"F005","reply":"fixed","text":"Both outlines are out and the floor runs on under them.","changed":["wall-2","wall-3","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("; the two tallest rocks.",".").replace("- The mound has no line: people walk up it.\n","").replace("- Low boulders, thin","- All free-standing rocks, thin").replace("- Whether the mound needs a line or a landmark.\n","- Whether the mound's ledge matches the ones on maps 3 and 13, which I cannot see.\n")
r+="""
## Round r1

- F001: the south-east pit ends blunt across its neck.
- F002: the mound has a ledge, winding in, open at the south where people walk up.
- F005: the two rock outlines are out, and the floor is plain there.
"""
open('out/report.md','w').write(r)

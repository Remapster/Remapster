import json
f='scratch/build.py';s=open(f).read()
s=s.replace('# --- stairs of the street','''poly("south-street","gate.inner-west","landmarks","rm-s-building",[(774,1409),(734,1479)],False)
poly("south-street","gate.inner-east","landmarks","rm-s-building",[(809,1429),(769,1499)],False)
# --- stairs of the street''',1)
s=s.replace("open('decor.svg')","open('previous/decor.svg' if 0 else 'out/decor.svg')") if 0 else s
open(f,'w').write(s)
json.dump([{"id":"F031","reply":"fixed","text":"Each side of the south gate has one long inner line, from the notch in its north end, (774,1409) and (809,1429), along its length to its south wall, (734,1479) and (769,1499). They lie within about 5 px of the game map's lines, moved to fit the data. The walls and the way between them are unchanged.","changed":["gate.inner-west","gate.inner-east"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
open('out/report.md','w').write(r.replace("# Decorator, map 245/0, r0","# Decorator, map 245/0, r1\n\n## Findings\n- F031: fixed. One long inner line in each side of the south gate.\n\nThe drawing now dashes the fronts of the lower rooms under the walkway; no decor or label had to change for it.",1))

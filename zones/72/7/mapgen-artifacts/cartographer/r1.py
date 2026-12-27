import json
p='out/drawing.svg'; s=open(p).read()
a='A87,87 0 0 1 929,961 Z"/>'
assert s.count(a)==1
s=s.replace(a,'A87,87 0 0 1 929,961 Z M950,996 L952,999 L955,999 L957,996 L955,993 L952,993 Z M952,1055 L955,1055 L957,1052 L955,1049 L952,1049 L950,1052 Z" fill-rule="evenodd"/>')
open(p,'w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='exit-label']
for e in h:
    if e['id']=='hall-basins':
        e['text']="Two low platforms with a turquoise disc: one on the round terrace at 955, 1024, one at 981, 1066. The floor runs on under them; F001 says how to draw them. The dark floor patterns in the hall are flat and no pits."
h.append({"id":"court-columns","for":["decorator","reviewer"],"applies_to":{"box":[948,991,959,1057]},"text":"The two small closed outlines at 954, 996 and 954, 1052 are thick round columns (F003), no holes or pits. A one-way arrow over the ledge should keep clear of them."})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"Both columns are drawn as small closed built outlines from their traced lines, at (954, 996) and (954, 1052). The floor is taken out inside them, as nobody walks there. They carry no hole or pit mark.","changed":["wall-ta28bf","wall-t61005","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r0\n\nThere were no remarks and no findings.','round r1\n\nThere were no remarks. One finding, F003: fixed. The two thick columns in the low part of the hall are drawn, from their traced lines. Nothing else in the drawing changed.')
r=r.replace('- Columns, piers, basins,','- The thinner columns, the piers, the platforms with their discs,')
r=r.replace("- Whether the editors","- Whether the other maps of the zone also leave the floor out inside such columns: I see this map only.\n- Whether the editors")
open('out/report.md','w').write(r)

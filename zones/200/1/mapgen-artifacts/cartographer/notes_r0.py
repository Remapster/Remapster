import json,re
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='gate':
        e['text']+=" The two eastern corners of the hall are cut at a slant, from (1144, 1107) to (1150, 1115) and from (1144, 1133) to (1150, 1125), as the remark east-gate-hall-corners asks; the opening, y 1115 to 1125, is unchanged."
        e['applies_to']['box']=[1138,1100,1184,1140]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
i=s.index('## The drawing as a whole')
s="""# Garlaige Citadel, map 200/1, round r0

## This round
- Remark east-gate-hall-corners, done: at I-9 the two eastern corners of the gate hall are cut at a slant, from (1144, 1107) to (1150, 1115) in the north and from (1144, 1133) to (1150, 1125) in the south. The floor follows. The opening to the east, y 1115 to 1125, is as it was.
- Nothing else changed in the drawing.

"""+s[i:]
open(p,'w').write(s)

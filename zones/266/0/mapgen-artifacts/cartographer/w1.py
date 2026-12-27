import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='river-terraces':
        e['text']="The terrace east of the west river, with the shaft in it, is a separate piece in the data too: no walkable floor joins it to the rest. No opening is missing. The west terrace is open to the ledge by the narrow way in E-6.";e['applies_to']={"box":[742,650,996,1036]}
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"You are right, and so was the handoff wrong. The line across the way is gone; wall-37 now runs on along the rock and ends at 600,755. The two floors are one piece, and reach now finds the west terrace from the exit. I corrected river-terraces: it now speaks of the east terrace only, where the ground climbs about 25 yalms in a few px at the one spot where the data's pieces touch.","changed":["wall-37","floor-10","floor-20"]},
{"id":"F002","reply":"fixed","text":"The terrace now runs on south-east to the river's bank, between the cliff of the plateau and the higher land. wall-16 is open in the south and ends on wall-10 and on the bank.","changed":["wall-16","floor-9","wall-tcd3ca"]},
{"id":"F004","reply":"fixed","text":"The hill has floor, closed in the south-east with the pale line wall-101 from 1606,1229 to 1657,1210. The rock on its top has no line of its own, as on the game map.","changed":["floor-39","wall-101"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read().replace("# Marjami Ravine, r0\n\nNo feedback and no findings were open. This is the first drawing.\n","""# Marjami Ravine

## r1
- F001: the way between the west ledge and the terrace by the river is open. The handoff was wrong there and is corrected.
- F002: the terrace in J-5 runs on to the river's bank.
- F004: the hill south of the ramp in M-9 has floor and a pale line in the south-east.
- After F001, every other place where two pieces of walkable floor touch was listed with the walls near it, and the two contacts of the river terraces were measured. No other closed way was found.
- The rest of the drawing is unchanged.

## r0
This was the first drawing; no findings were open.
""")
open('out/report.md','w').write(r)

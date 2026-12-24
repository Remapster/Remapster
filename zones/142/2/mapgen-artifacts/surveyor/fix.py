import json
p='out/handoff.json';d=json.load(open(p))
for x in d:
    if x['id']=='pillars':
        x['id']='pillars-and-rocks'
        x['text']="Four holes inside the caves have no floor at all, by the data: pillars at (219, 230), (230, 218), (266, 230) and (282, 245), in map units. Five other small shapes are low rocks or humps, about 1 to 2 yalms over the floor, with open space above and no path onto them: (260, 186), (282, 232), (261, 251), (309, 260) and (251, 204). The game map draws none of the nine. The preview gives some a wall line and some none."
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
i=s.index('- `pillars`')
s=s[:i]+"- `pillars-and-rocks`: four holes are taken for pillars and five shapes for low rocks from the heights in the data. I did not look at each one in 3D.\n"
open(p,'w').write(s)

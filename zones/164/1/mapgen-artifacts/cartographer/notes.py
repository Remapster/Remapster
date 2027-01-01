import json
p='out/handoff.json'
d=json.load(open(p,encoding='utf-8'))
d=[e for e in d if e['id'] not in ('east-way-dashed','east-gate')]
d.append({"id":"east-way-dashed","for":["reviewer"],"applies_to":{"box":[1144,1106,1192,1134]},
"text":"The way past the east gate, floor-10, has dashed sides on purpose: the remark east-way-covered asks for it. This replaces the solid sides that F001 asked for on floor-10. floor-9, past the door _4kx, keeps the solid sides of F001: no remark names it."})
d.append({"id":"east-gate","for":["decorator","reviewer","editor"],"applies_to":{"box":[1144,1110,1156,1130]},
"text":"The gate _4k0, two metal leaves 6 yalms wide, stands across the way to 164/2 at about (1150, 1120). The geometry shows it shut. The data here does not say how it opens, or whether it needs an item, so I cannot tell if it is a gate for R-03 or one that is drawn open (E-01). The drawing leaves the way open, 12 px wide between the walls at y 1114 and 1126; no gate is drawn."})
json.dump(d,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

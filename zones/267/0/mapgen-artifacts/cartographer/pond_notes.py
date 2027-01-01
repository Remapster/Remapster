import json
p='out/handoff.json'
h=json.load(open(p))
i=next(k for k,e in enumerate(h) if e['id']=='east-hollow-pit')
h[i]={"id":"east-hollow-pond","for":["decorator","reviewer"],
"text":"Remark hollows-with-water, W-12: the hollow at (1279, 1034) holds deep water, so it is a pond and no pit. Its edge is the closed line wall-64, now without data-pit, with no floor inside. Decorator: fill it with the pond colour, rm-f-pond (S-03), up to that line. This takes back the older entries east-hollow-pit (cartographer) and arena-pit (surveyor), as far as they call it a pit or leave it open. The 3D view and the game map show no water there; that says nothing against it. wall-62 and wall-63 have no water and stay pits.",
"applies_to":{"box":[1266,1022,1296,1044]}}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')

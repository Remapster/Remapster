import json
p='out/handoff.json'
h=json.load(open(p))
h.append({"id":"exit-doorway-narrow","for":["reviewer","cartographer"],"meant":True,"applies_to":{"box":[1112,1074,1128,1102]},
"text":"svgq.py reach calls exit z20c not reachable because its doorway is 10 px wide. That is no mistake: the texture and the walkable floor show a doorway this narrow at (1120, 1088), and people walk through it."})
json.dump(h,open(p,'w'),indent=2);open(p,'a').write('\n')

import json
p='out/handoff.json'; h=json.load(open(p))
keep={e['id']:e for e in h}
new=[{"id":"south-left-out","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[704,1138,1240,1632]},
"text":"Left out on purpose after the remark no-torn-arena: both tunnels south of the gates at y 1136, the torn round arena, its south-east tunnel and the broken west tunnel. The pictures and walkable.geojson still show them. Draw no floor, lines, landmarks, labels or arrows there. This settles F001 and F002; the arena is map 67/101."},
{"id":"shut-gates","for":["decorator","reviewer"],"applies_to":{"box":[728,1128,1008,1144]},
"text":"The two gates at (755,1136) and (980,1136) are closed built walls from side to side, and the ways end there (remark no-torn-arena). They are no doors in the data. The door _1v0 at (980,912) further north is another one and stays open."}]
new+=[keep[i] for i in ('door-1v0','hall-ledges','way-out-short')]
json.dump(new,open(p,'w'),indent=2)

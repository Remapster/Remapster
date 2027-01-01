import json
p='out/handoff.json'; h=json.load(open(p))
i=next(i for i,e in enumerate(h) if e['id']=='gates')
h[i]={"id":"gates","for":["decorator","reviewer"],"applies_to":h[i]["applies_to"],
"text":"These gates stand as open arches in the 3D view, each looked at, and are drawn open: (640,790), (768,656), (896,784), (714,877), (662,912), (764,912), their mirror images east and south, and (1152,1296). Not among them are the four shut gates, see shut-gates. The door _11n at (896,1296) is shut in the 3D view but is a door in the data that can move, so it is drawn open to its width."}
h.insert(i+1,{"id":"shut-gates","for":["decorator","reviewer"],"applies_to":{"box":[860,630,1190,1200]},
"text":"Remark shut-gates: four gates are closed with a built wall line on purpose, wall-24 (1024,656), wall-25 (1024,1168), wall-26 (896,1040), wall-27 (1152,1040). Fixed door leaves fill them in the 3D view. walkable.geojson and the traced lines show the way open there; that is a known difference. The two south ramps end at the shut doors, and the floor on both sides stays at full strength: people get to both by other ways. The way up into the middle hall is by the two north ramps. No arrow and no door symbol."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

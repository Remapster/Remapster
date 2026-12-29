import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"shore-kink","for":["cartographer"],"text":"Where wall-8 meets wall-26 at (1135, 1184), the two lines make a tiny loop on the finished map, about 5 px wide. Small, but visible when zoomed in.","applies_to":{"box":[1124,1172,1150,1200]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)

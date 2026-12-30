import json
p='out/handoff.json'; h=json.load(open(p))
new=[{"id":"banner-moved","for":["reviewer"],"applies_to":{"box":[1520,1091,1864,1476]},
"text":"banner-bastok: the banner came from the original at (1472, 1347), where it touched the label Bastok Markets [S], which only this map has there. It now stands at (1520, 1091), full size, the free place nearest to the exit by svgq banner (N-16). That is about 90 px higher than the game map prints it and than the top of the box in the remark, so it differs from the original on purpose."},
{"id":"oldton-arrow-gone","for":["reviewer"],"applies_to":{"box":[1344,680,1480,768]},
"text":"The brown arrow at K-6, (1392, 714) to (1460, 689), came over with the changes of the original and is taken out: the exit there is gone in this zone (rows 79 and 81 of the brief), the cave is closed at its end, and E-11 allows no arrow. The original keeps its arrow."}]
h=[e for e in h if e['id'] not in {n['id'] for n in new}]+new
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)

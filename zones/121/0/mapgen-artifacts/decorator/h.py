import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='ponds']
h.append({"id":"ponds","for":["reviewer","cartographer"],"applies_to":{"box":[640,1024,1210,1274]},
"text":"hollows-with-water: the four hollows inside wall-4, wall-5, wall-6 and wall-7 are filled as ponds, pond-1 to pond-4, class rm-f-pond, each on exactly the points of its wall line. They have no second outline: the cartographer's line is the edge. The three small pools at (714, 975), (882, 1163) and (1007, 1355) are not drawn, as the floor runs over them; whether they should show is the cartographer's question to the editors."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)

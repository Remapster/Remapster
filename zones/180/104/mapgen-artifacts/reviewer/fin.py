import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clear and true to the data: one arena with three pillars and a low platform, one straight corridor with two flights of steps, and one named exit at the east door. All walls join, nothing crosses the way, and there are no findings."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d["coverage"]),d["new"],d["changes"],d["remarks"])

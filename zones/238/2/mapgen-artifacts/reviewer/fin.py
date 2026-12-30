import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The name Blacktea River now lies on the river, on one line and turned along it, as the remark river-name-on-water asks. The rest of the map is sound: all ways are open, the gold buildings, lake and walkways follow the game map, and every name is clear of the walls. No new findings."
d["remarks"]={"decorator:river-name-on-water":"followed"}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d["coverage"]), d["remarks"])

import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="One closed floating island with 32 ruined pillars on open ground. The rim is one unbroken natural line that follows the edge of the ground, the floor is even, and every pillar stands where it is drawn. Nothing to raise."
d["remarks"]={"decorator:wood-round-the-arena":"followed"}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)

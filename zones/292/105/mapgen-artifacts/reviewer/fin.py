import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="One long grass arena with a closed rim, now with the bamboo wood drawn all round it, as the remark bamboo-round-the-rim asks. The wood stays off the floor and the rim and shows a player why the arena ends. No findings."
d['remarks']={"decorator:bamboo-round-the-rim":"followed"}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),d['new'],d['changes'])

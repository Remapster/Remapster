import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="One flat, closed island with two ruins, three lone pillars and shrubs, all where the data has them. The rim follows the visible edge of the ground and no way leads off it. The only fault is a blemish for compose: the open ends of the north-west ruin's walls do not taper."
d['remarks']={"decorator:wood-round-the-arena":"followed"}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

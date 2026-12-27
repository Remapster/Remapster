import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ship reads at once: deck, two open gangways, shut cabin, mast, hatches and beams all stand where the texture and the height map have them. Lines join, the parts nobody reaches are pale, and no water is drawn round the ship. No findings."
d['remarks']={"decorator:no-sea":"followed"}
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))

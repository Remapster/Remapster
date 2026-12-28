import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ship reads at once: deck, shut cabin, mast, hatches and beams stand where the texture and the height map have them. Both boarding platforms are now closed at their outer ends with the rail's own line, and stay open to the deck. No findings."
d['remarks']={"cartographer:platforms-closed":"followed"}
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']),d['new'],d['changes'])

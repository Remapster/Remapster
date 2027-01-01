import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A closed arena with one natural rim on the true edge of the ground, plain floor and 32 stone posts that stand where the data has them. There is no exit, no named place and no wood round it, so nothing is missing. No findings."
d['remarks']={"decorator:wood-round-the-arena":"followed"}
d['new']=[];d['changes']=[]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))

import json,sys
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update(json.load(sys.stdin)); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

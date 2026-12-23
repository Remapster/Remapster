import json,sys
p='out/review-delta.json'
d=json.load(open(p))
f=json.loads(sys.argv[1]); d['new'].append(f)
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['new']))

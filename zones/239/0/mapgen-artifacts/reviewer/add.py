import json,sys
p='out/review-delta.json'; d=json.load(open(p)); d['new'].append(json.loads(sys.stdin.read())); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['new']))

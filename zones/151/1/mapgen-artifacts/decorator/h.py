import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='rock-fills']
json.dump(h,open(p,'w'),indent=1)

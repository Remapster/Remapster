import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='west-tunnel-mouth']
json.dump(h,open(p,'w'),indent=2)
print([e['id'] for e in h])

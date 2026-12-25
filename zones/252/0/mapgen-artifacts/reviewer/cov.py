import json,sys
p='out/review-delta.json'
d=json.load(open(p)); d['coverage'].update(json.loads(sys.argv[1])); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))

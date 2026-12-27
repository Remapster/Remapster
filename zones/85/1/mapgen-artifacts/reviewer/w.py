import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
d['coverage'].update(json.loads(sys.stdin.read()))
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']))

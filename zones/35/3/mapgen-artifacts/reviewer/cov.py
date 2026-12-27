import json,sys
p='out/review-delta.json'
try: d=json.load(open(p))
except FileNotFoundError: d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d['coverage'].update(json.load(sys.stdin)); json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))

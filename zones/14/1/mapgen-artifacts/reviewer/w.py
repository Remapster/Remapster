import json,sys
p='out/review-delta.json'
try: d=json.load(open(p))
except Exception: d={"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
d["coverage"].update(json.loads(sys.argv[1]))
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

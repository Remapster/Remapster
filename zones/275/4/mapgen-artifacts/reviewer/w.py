import json,sys
p='out/review-delta.json'
try: d=json.load(open(p))
except Exception: d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d["coverage"].update(json.loads(sys.stdin.read()))
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

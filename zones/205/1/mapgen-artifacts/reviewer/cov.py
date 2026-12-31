import json,sys
p='out/review-delta.json'
try: d=json.load(open(p))
except FileNotFoundError: d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for a in sys.argv[1:]:
    c,t=a.split('=',1); d['coverage'][c]=t
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

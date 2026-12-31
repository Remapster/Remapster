import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin:
    l=l.strip()
    if l: c,t=l.split(': ',1); d['coverage'][c]=t
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']))

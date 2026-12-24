import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for a in sys.argv[1:]:
    c,t=a.split('=',1)
    for k in c.split(','): d["coverage"][k]=t
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d["coverage"]))

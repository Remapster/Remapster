import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d["coverage"].update(a.split("=",1) for a in sys.argv[1:])
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
print(len(d["coverage"]))

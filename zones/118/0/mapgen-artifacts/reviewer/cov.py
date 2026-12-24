import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"Review in progress.","remarks":{},"coverage":{},"new":[],"changes":[]}
d["coverage"].update(json.load(sys.stdin))
json.dump(d,open(p,'w'),indent=1)
print(len(d["coverage"]),"cells")

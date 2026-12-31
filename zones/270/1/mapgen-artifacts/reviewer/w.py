# add words to out/review-delta.json: stdin lines "CELL: words"
import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin:
    if ':' in l:
        c,w=l.strip().split(':',1)
        for k in c.split(','): d['coverage'][k.strip()]=w.strip()
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))

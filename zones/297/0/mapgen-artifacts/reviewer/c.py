import json,os,sys
p="out/review-delta.json"
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"The one open fault is mended: the two names of ways into Dynamis are gone with their leaders, and Ru'Lude Gardens is the only name at the only exit. Nothing else in the map changed.","remarks":{},"coverage":{},"new":[],"changes":[]}
d["coverage"].update(a.split("=",1) for a in sys.argv[1:])
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)

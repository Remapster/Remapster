import json,sys,os
p="out/review-delta.json"
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"The decorator joined the label of exit z2ck to its mound with a leader and moved the arrow to Jugner Forest [S] to the end of its road. Both are right now; nothing medium or worse is open.","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.loads(sys.argv[1]); d["coverage"].update(a.get("c",{})); d["changes"]+=a.get("f",[])
json.dump(d,open(p,"w"),indent=1)

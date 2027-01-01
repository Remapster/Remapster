import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"The two names of ways into Dynamis are gone. Windurst Walls is now the only name at the tower, and its arrow points into the archway. The rest of the map is as it was in the last review, and nothing is left open.","remarks":{},"coverage":{},"new":[],"changes":[]}
d["coverage"].update(json.loads(sys.argv[1]))
if len(sys.argv)>2: d["changes"]=json.loads(sys.argv[2])
json.dump(d,open(p,'w'),indent=1)

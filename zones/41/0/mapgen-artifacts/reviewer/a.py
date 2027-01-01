import json,os,sys
p="out/review-delta.json"
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"The map is Qufim Island as the approved original has it, with its three ways out closed by a wall and nothing drawn behind them. The name Dynamis - Qufim is gone with its leader and dot, and the ground it stood on is clean. Nothing more to change.","remarks":{},"coverage":{},"new":[],"changes":[{"id":"F001","status":"fixed","why":"Label, leader and dot are gone from labels.json and from the map; the narrow way at (1041, 892) is clear and open, and the walls and ledge-3 beside it are whole. Outpost and Sea of Shu'Meyo are unchanged."}]}
for a in sys.argv[1:]:
    c,w=a.split("=",1); d["coverage"][c]=w
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)

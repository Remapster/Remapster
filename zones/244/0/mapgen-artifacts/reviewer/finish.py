import json
p="out/review-delta.json";d=json.load(open(p))
d["summary"]="Upper Jeuno reads well, and Artisan Bridge now has the type place, turned along its street without touching a wall. One thing sends the map back: the east alley is drawn open past the rope barrier that closes it. The gold of M & P's Market is also shorter than on the game map, a low finding; both older findings in the tower plaza are fixed."
d["remarks"]={
"cartographer:shaft-as-pit":"followed: wall-taa00b is one closed line round the shaft, filled brown, with its north side on the end of the yard's ledge",
"decorator:viette-leader-corner":"followed: the name stands between the grid lines at 704 and 832, the leader bends at (1228,768) and keeps clear of the hall's corner",
"decorator:stables-dot":"followed: dot at (920,874), bend at (1200,681), the name where it was",
"decorator:temple-dot":"followed: dot at (1000,1220), in the middle of the western half of the roof",
"decorator:shields-dot":"followed: dot at (1080,1110); the leader leaves through the shop's free wall. It is behind the counter, off the data's floor, but inside the shop, and the remark goes first"}
d["changes"]=[
{"id":"F006","status":"fixed","why":"the circle is gone; the pillar wall-6 is a plain square with paper inside, as on the game map"},
{"id":"F007","status":"fixed","why":"plaza-plinth keeps its outline and shows the street floor inside"}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)

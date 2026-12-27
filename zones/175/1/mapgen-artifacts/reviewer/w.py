import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"The hole in the middle chamber is gone: plain floor runs on there, with the closed coffin on it as a small landmark. Nothing else changed since the last review, and the map matches the approved original everywhere else.","remarks":{},"coverage":{},"new":[],"changes":[{"id":"F001","status":"fixed","why":"wall-110 and its gap in floor-1 are gone, and the floor runs on. The coffin stands there at its true place and size, closed, and leaves floor free on all sides."}]}
d["coverage"].update(json.loads(sys.argv[1])); json.dump(d,open(p,'w'),indent=1)

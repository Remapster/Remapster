import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clear and true: one connected cave, three open exits with their names, and solid sides that fade past each exit, as the ticket asks. The five burrows are gone and the four free rocks have bare paper inside. F002 is fixed and nothing new is raised."
d["remarks"]={"cartographer:burrows-out":"followed","decorator:free-rocks-bare-paper":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F002","status":"fixed","why":"The fills are gone and the floor is cut out along the outlines. At zoom 8 to 10 bare paper meets the inner side of the line all round in all four rocks: ledge-t10658, ledge-t7fd9f, ledge-1 and ledge-2."}]
json.dump(d,open(p,'w'),indent=1)

import json
p="out/review-delta.json";d=json.load(open(p))
for n in d["new"]:
    if n["map"]=="275/9" and n["role"]=="decorator": n["ids"]=["wall-t2388c","wall-taad7e"]
    if n["map"]=="275/5" and "narrower" in n["title"]: n["text"]=n["text"].replace("drawn about 44 px across","drawn about 49 px across")
json.dump(d,open(p,"w"),indent=1)
assert " art " not in open(p).read()

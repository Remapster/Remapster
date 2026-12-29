import json
p="out/review-delta.json";d=json.load(open(p))
for n in d["new"]:
    if n["map"]=="275/10": n["ids"]=["wall-te0efd"]; n["text"]=n["text"].replace("The wall to open is the one across the end at y 1173.","The piece to open is the one of wall-te0efd from 1267,1173 to 1285,1173.")
json.dump(d,open(p,"w"),indent=1)
import re
for n in d["new"]:
    s=open("maps/%s/drawing.svg"%n["map"][4:]).read()+open("maps/%s/decor.svg"%n["map"][4:]).read()
    for i in n["ids"]: assert f'id="{i}"' in s,(n["map"],i)
print("ok")

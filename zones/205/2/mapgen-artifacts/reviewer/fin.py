import json
p="out/review-delta.json"; d=json.load(open(p))
d["coverage"].update({"G-10":"the second pit is filled right up to its line; the way stays open round it","H-10":"unchanged, clean","G-11":"unchanged, clean"})
d["summary"]="All three open findings are fixed and nothing else moved. The ring, its two breaks and the eight passages read clearly, and the two pits now read as drops."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"Both humps are gone in I-8 and H-9, outline and floor; the ring's closed ends and wall-1 are whole."},
{"id":"F002","status":"fixed","why":"Both pits, in F-7 and G-10, carry data-pit and are filled brown right up to their lines, with no strip of floor, and the ways round them stay open."},
{"id":"F003","status":"fixed","why":"The sides of the passage in E-7 go on solid from the tunnel walls and fade out, like those of the other passages."}]
json.dump(d,open(p,"w"),indent=1)

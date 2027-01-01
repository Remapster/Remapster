import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"tenshodo-stairs-left-out","for":["reviewer"],"applies_to":{"box":[1262,906,1290,940]},
"text":"For compose: stairs.tenshodo is in decor.svg, on stairs with rm-s-stair, in the group inn-passage, but compose leaves it out, so the map still shows plain floor (F033). The same lines drawn in the open street do come through, so it seems to drop stairs inside an outline on interiors. F-08 wants this flight drawn. I did not move it to another layer to get round this."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/replies.json'; r=json.load(open(p))
r[0]['reply']='partly'
r[0]['text']=r[0]['text'].replace('is drawn: six','is in decor.svg: six')+" But it does not show on the map yet: compose leaves it out. The same lines in the open street do come through, so it seems to drop stairs inside an outline on interiors. That is for compose; see the handoff tenshodo-stairs-left-out."
json.dump(r,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a='- F033: fixed. The flight down to the Tenshodo hall is drawn, six treads.'; assert a in s
s=s.replace(a,'- F033: partly. The flight down to the Tenshodo hall is in decor.svg, six treads, but compose leaves it out, so the map does not show it yet. The same lines in the open street do come through; it seems to drop stairs inside a room or passage outline.')
open(p,'w').write(s)

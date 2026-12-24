import json
p='out/handoff.json'; d=json.load(open(p))
h=next(x for x in d if x['id']=='selbina-label')
h['applies_to']={'box':[840,1165,985,1245]}
h['text']=("The Selbina exit has no arrow on purpose: the editors' remark selbina-label asks for it, and it goes before E-05. "
 "The name stands in the middle of the land south of the way, lower than before, as the remark asks. "
 "The grid line y 1216 runs through the foot of the letters, against N-05: between the way and that line there is no room for the name with space above it, and the game map prints it across the same line.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)

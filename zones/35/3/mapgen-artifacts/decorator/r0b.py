import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='arrows-small']
for e in h:
  if e['id']=='machine-on-platform-edge':
    e['text']="In the south room the machine's ring lies on the outline of the platform on purpose, as the brief's machine-bridge has it. Its three legs go out over the light shaft, which has no fill (remark light-shafts-not-brown)."
  if e['id']=='machine-drawing':
    e['text']="The machines are drawn after the words of F006 and the texture. The drawing of 35/2 is not in the decorator's folder, so nobody has compared the two yet. Unchanged in this run: the small hooks at the ring's ends and the thick band at (1024, 1088), which the review of F006 names, are still there, to be settled together with 35/2."
h.insert(0,{"id":"no-balcony-arrows","for":["reviewer"],"text":"The ten balconies have no red arrow on purpose (remark no-drop-balconies): in the game an unseen wall stops people at the edge. Their ledge lines stay whole. F005 is withdrawn.","applies_to":{"box":[1010,482,1038,518]}})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)

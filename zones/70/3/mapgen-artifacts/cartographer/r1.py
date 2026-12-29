import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='counter-line':
        e.clear(); e.update({"id":"counter-line","for":["decorator","reviewer"],"text":"The counter in the north hall has no wall line any more (F002): the floor is plain there, and the counter is the decorator's to draw (F003). Its front runs (1040,1068), (1031,1059), (1027,1059), (1000,1086), (1000,1094), (981,1113), and it lies on the south-east side of that line. Both ends meet the hall's walls. It is 1.0 yalm high, so svgq drops may list it; that is no missing ledge.","applies_to":{"box":[978,1056,1044,1122]}})
    if e['id']=='bastok-mines-exit':
        e['text']+=" Its sides are solid, as on the other stable maps (F004)."
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"wall-1 is out and the floor is unchanged. The handoff no longer tells the decorator to leave the counter alone; it now gives the line of its front.","changed":["wall-1"]},
{"id":"F004","reply":"fixed","text":"floor-2 has data-covered=\"no\", so the sides of the way out are solid and fade out.","changed":["floor-2"]}],open('out/replies.json','w'),indent=1)

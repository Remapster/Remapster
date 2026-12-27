import json
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='auction-house':
        l['anchor']['map']=[812,1050]; l['label']['offset']=[-562,-162]; l['leader']['points']=[[-228,-144]]
    if l['id']=='embassy-windurst':
        l['anchor']['map']=[1127,1136]; l['label']['offset']=[457,136]; l['leader']['points']=[[413,121]]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pillars-true-place':
        e['text']="Six small pillars stand at their place in the texture (M-03). The game map has five, some of them elsewhere. A seventh, in the north-east pit of the Quadrangle at about (1085, 1071), is left out: the game map has none there, and the pit fill covers its place (W-12)."
h.append({"id":"pits-clear","for":["reviewer"],"text":"No decor or label lies on the seven pits (W-12). The bed at (950-973, 1066-1088) and the stairs to the lower court stand beside them. The pillars in the two hall pits are not drawn.","applies_to":{"box":[950,826,1101,1238]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

import re,json
p='out/drawing.svg'; s=open(p).read()
a='<path id="floor-3" data-layer="context" class='
assert s.count(a)==1
s=s.replace(a,'<path id="floor-3" data-layer="context" data-covered="yes" class=')
s,n=re.subn(r'<path id="ledge-(8|9|10)"[^>]*/>\n','',s); assert n==3
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hut-stage':
        e.pop('meant',None)
        e['text']="Wooden stage with an open hut, 1.1 yalm over the cave floor, with a ramp in the south-east. It has no ledge on purpose: W-05 gives a wooden stage up to about 1.5 yalms a line only where the game map draws one, names this map, and the game map draws none here. ledge-8 and ledge-9 of the last run are gone."
    if e['id']=='south-stage':
        e.pop('meant',None)
        e['text']="Low wooden stage with crates, 1.4 yalm high. It has no ledge on purpose, by W-05 as at hut-stage. ledge-10 of the last run is gone, so south-crates no longer has a line to keep clear of."
h.append({"id":"north-way-dashed","for":["decorator","reviewer"],"applies_to":{"box":[788,926,812,962]},
"text":"The way past gate _4k9 has dashed sides on purpose (floor-3, data-covered=\"yes\"), by the remark north-way-covered: the gate fills the whole way. The west way past door _4kv keeps its solid sides (floor-2, \"no\"), as F001 and F004 asked. So the two ways to 164/2 differ, and F001's reason, that they should look alike, no longer holds."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

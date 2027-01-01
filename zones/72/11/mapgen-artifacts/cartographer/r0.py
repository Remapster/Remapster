import json,re
p='out/drawing.svg'; s=open(p,encoding='utf-8').read()
for i in ('wall-1','wall-tc6f88','wall-t3059b'):
    a=f'id="{i}" class="rm-s-wall_built" data-layer="walls"'
    assert s.count(a)==1
    s=s.replace(a,a+' data-unreached="1"')
open(p,'w',encoding='utf-8').write(s)
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='balcony-ledge':
        e['text']="The line round the balcony and along v 964 is a ledge the game map does not draw: the lower hall north of it lies 4.5 yalms below the hall. An unseen wall on the edge stops people (tried in the game on 2026-12-27), and no other way in is known, so the lower hall is an island on purpose. The ledge bounds the hall people walk in and keeps its full strength. No red arrow belongs here."
h.insert(1,{"applies_to":{"box":[956,900,1092,966]},"for":["decorator","reviewer"],"id":"lower-hall-pale","text":"By the remark ticket-2026-12-31 the outer walls of the lower hall are pale on purpose: wall-1, wall-tc6f88 and wall-t3059b have data-unreached=\"1\". The remark says the outer walls only, so the ledge, the walls of the hall, the floor and the two columns (wall-t2c83a, wall-t5e39c) are unchanged. F-03 alone would make the columns pale too, as finding F005 proposed; compare them with the other maps of the zone (Z-01)."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

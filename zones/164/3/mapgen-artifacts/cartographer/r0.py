import json,re
p='out/drawing.svg';s=open(p).read()
ring='M940,990 L943,993 L950,993 L954,991 L953,989 L948,987 L943,988 Z'  # runs against floor-4, so it is a hole
a='L909,999 L898,998 Z"/>'
assert s.count(a)==1 and 'wall-rock' not in s
s=s.replace(a,a[:-3]+' '+ring+'"/>')
b='<path id="wall-5" '
assert s.count(b)==1
s=s.replace(b,f'<path id="wall-25" data-layer="walls" class="rm-s-wall" d="{ring}"/>\n'+b)
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='left-out':
        e['text']="Left out of the walls as small: the four pillars of the upper hall, each under 9 square yalm; the decorator has drawn them as small squares (F006). The round stone furnace in the middle of the hall at (1184, 858) could be a landmark."
h.append({"id":"free-rock","for":["decorator","reviewer"],"text":"Rock column from floor to ceiling, free in the cave (wall-25). Closed outline with bare paper inside, by W-08 and F009; the game map leaves it out. It is no hole and no pit, so it has no mark. People walk round it on both sides: keep both ways clear.","applies_to":{"box":[938,985,956,995]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F009","reply":"fixed","text":"The rock has one closed natural outline, wall-25, x 940 to 954 and y 987 to 993, along the gap in the height map. Its floor is taken out of floor-4, so bare paper shows inside. The way is open on both sides. The handoff entry left-out no longer names the rock.","changed":["wall-25","floor-4"]}],open('out/replies.json','w'),indent=1)

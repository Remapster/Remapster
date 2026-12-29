import json,subprocess,sys
def q(*a): subprocess.run(['./mgpy','svgq.py',*a],check=True,stdout=subprocess.DEVNULL)
done=[]
for n in ('north','northeast','south','southwest'):
    b='platform-'+n
    q('set',b,'class=rm-f-paper rm-s-building'); q('set',b+'-disc','class=rm-f-paper rm-s-decoration','r=5')
    done+=[b,b+'-disc']
    if n in('northeast','southwest'):
        for i in range(1,5): q('set',f'{b}-post-{i}','class=rm-f-ink'); done.append(f'{b}-post-{i}')
cols=[('north-half','north-hall-1',992,800),('north-half','north-hall-2',1056,800),('north-half','west-hall-1',864,992),('north-half','west-hall-2',864,1056),('north-half','west-chamber',960,1024),
('south-half','east-hall-1',1184,992),('south-half','east-hall-2',1184,1056),('south-half','south-hall-1',992,1248),('south-half','south-hall-2',1056,1248),('south-half','east-chamber',1088,1024)]
new=[]
for g,i,x,y in cols:
    q('add',g,f'<circle id="column-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="6"/>'); new.append('column-'+i)
json.dump([
{"id":"F001","reply":"fixed","text":"Squares are rm-f-paper rm-s-building, circles rm-f-paper rm-s-decoration with r 5, posts rm-f-ink. The posts keep r 3, as the finding names no other size.","changed":done},
{"id":"F002","reply":"fixed","text":"The ten wide columns are drawn at the places given, r 6, rm-f-paper rm-s-decoration. The texture also shows four thinner columns in each of the six chambers, about 14 px from its middle on both axes. The finding does not ask for them here, so they are not drawn.","changed":new}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='teleporter-platforms': e['text']="The four platforms are not on the game map. They are drawn as on 74/5 and 74/6, with paper inside, though people can walk on them. Those in H-9 and I-7 are the teleporters, with four posts each. Their blue tops are no water."
h=[e for e in h if e['id']!='columns']
h.append({"id":"columns","for":["reviewer"],"text":"The ten wide columns are not on the game map. They are drawn as on 74/5 and 74/6. The four thinner columns in each of the six chambers are left out.","applies_to":{"box":[826,762,1222,1286]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator report, map 74/4, r1

- F001, fixed: the four platforms have a dark outline and paper inside, the discs r 5, the posts dark ink.
- F002, fixed: ten wide columns added, r 6, at the places the finding gives.

As before: two flights of stairs at the true width of their treads, no water, and no labels, as the game map prints no names and the map has no exits.

Unsure of: each of the six chambers also has four thinner columns. The finding lists only the wide ones, so the thinner ones are left out. If 74/5 draws them in chambers like these, they belong here too, with r 4.
""")

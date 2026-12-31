import json,re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="ledge-3"[^>]*/>\n','',s); assert n==1
a='id="wall-14" class="rm-s-wall_built" data-layer="walls" data-hole="1"'; assert s.count(a)==1
s=s.replace(a,a.replace('data-hole','data-pit')); open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['ne-seam']['text']="At x 1216, from the inner rim to the outer wall, the stairs end at 172, 12 yalm over the chamber floor at 160. No line stands there, on purpose: the stairs go on west to 158/3 at that height, and spiral stairs that go on stay open at their end (E-03 for dungeons). No floor is drawn past it, as that would hide floor people walk on here. This corrects my earlier note, which spoke of a line."
d['se-seam']['text']="At x 1216, y 1159 to 1197, no line stands, on purpose (remark south-east-stairs-open), though the ground differs by 12 yalm. East of it, at 172, the stairs go on to 158/3, over the landing in the north-west quarter; west of it, at 160, the way comes from 158/1. Neither way on can be drawn without covering floor of this map. The dashes that show how the stairs go on (E-03) are the decorator's."
d['stair-wells']['text']="The round middle of the south-west stairs is an open shaft over floor of 158/1. A rim about 1.0 to 1.4 yalm high keeps people out, so it is now marked as a pit, as W-12 says for this very place (G-10). The game map shows plain floor there."
d['stair-wells-se'].update({"for":["decorator","reviewer","editor"],"text":"The south-east well has the same kind of rim (about 1.2 to 1.3 yalm where measured) over floor of 158/1, so by W-12 it would be a pit, like the south-west one. It keeps its hole mark only because the remark south-east-stairs-open says that the well with its fill stays as it is. The two wells therefore have different fills. Editor: should this one be a pit too?"})
r=d['ramps']; r['id']='stairs'
r['text']="The ways up in three chambers are stairs with real steps of about 0.25 yalm (settled in F006), left as plain floor here for the decorator's step lines. This takes back my earlier note that called them smooth ramps. North-east: from 160 at the west (y 832) by north and east to 172 at the south (x 1216). South-west: from 160 at the north (x 832) down by north-west to 156 at the west (y 1216). South-east: from 160 at the north by west, south and east to 172 at the north."
d['ne-gamemap-line']['text']=d['ne-gamemap-line']['text'].replace('ramp','stairs').replace('the turn of the stairs that belongs','the turn of the stairs that belongs')
d['sw-way']['text']=d['sw-way']['text'].replace('The ramp goes on','The stairs go on')
json.dump(h,open(p,'w'),indent=1)

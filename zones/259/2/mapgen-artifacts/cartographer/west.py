import json
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep('<path id="floor-8" class="rm-f-floor_built" data-layer="context" data-covered="yes" d="M544,759 L576,759 L576,777 L544,777 Z"/>\n','')
rep('d="M680,759 L576,759"/>','d="M680,759 L576,759 L576,777 L680,777"/>')
rep('<path id="wall-tc9b82" class="rm-s-wall_built" data-layer="walls" d="M576,777 L680,777"/>\n','')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='west-stairs':
        e['id']='west-end-closed'
        e['applies_to']={'box':[544,752,584,784]}
        e['text']="Closed on purpose, by the remark west-stairs-shut: nobody can go up the stairs at the west end of the corridor. The two walls and the end at x 576 are one line, and nothing is drawn west of it: no floor, no stairs, no name, no arrow. The small box the game map draws there is left out."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)

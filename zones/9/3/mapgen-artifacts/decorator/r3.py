import re,json
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<rect id="pit-rim-[^>]*/>\n','',s)
s=re.sub(r'<(circle|path) id="lift-[^>]*/>\n','',s)
L=[('north',1056,864),('east',1184,1056),('west',864,1056),('south',992,1184)]
for n,x,y in L:
    x2=''.join(f'<rect id="lift-{n}{t}" data-layer="landmarks" class="rm-s-decoration" x="{x-w//2}" y="{y-w//2}" width="{w}" height="{w}"/>\n' for t,w in(('',30),('-inner',14)))
    s,k=re.subn(r'(<g id="%s-rooms"[^>]*>\n)'%n,lambda m:m[1]+x2,s); assert k==1
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p))
j['labels']=[l for l in j['labels'] if not l['id'].startswith('lift.')]
O={'north':([36,0],'left','middle'),'east':([36,0],'left','middle'),'south':([-38,0],'right','middle'),'west':([0,36],'center','top')}
for n,x,y in L:
    o,a,v=O[n]
    j['labels'].append(dict(id='lift.'+n,type='door',anchor={'map':[x,y]},label=dict(text='Lift',offset=o,align=a,valign=v),note="zone: finding F001, the name 9/4, 9/13 and 9/15 give their lifts. The game's map prints no name here. Beside its room, as inside the room it would cover the lift."))
json.dump(j,open(p,'w'),indent=2)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('lift-emblems','pit-rims')]
h.append({"id":"lift-sign","for":["reviewer"],"text":"The two squares, one in the other, and the name Lift mark the lifts @097, @098, @099 and @09a, as on 9/4. The game's map draws and names none of them. The three open pits keep only their own walls.","applies_to":{"box":[838,838,1210,1210]}})
json.dump(h,open(p,'w'),indent=2)

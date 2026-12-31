import json,re
S='<path id="%s" data-layer="stairs" class="rm-s-stair" d="%s"/>'
def v(xs,y0,y1): return ' '.join(f'M{x},{y0} L{x},{y1}' for x in xs)
def h(ys,x0,x1): return ' '.join(f'M{x0},{y} L{x1},{y}' for y in ys)
st=lambda a:range(a,a+41,5)
g={
'north-corridor':[S%('stairs-north-west',v(st(912),885,907)),S%('stairs-north-east',v(st(1096),885,907))],
'west-corridor':[S%('stairs-west',h(st(912),885,907)),S%('stairs-west-exit',h(range(1099,1125,5),885,907))],
'east-corridor':[S%('stairs-east-exit',h(range(1163,1179,5),1141,1163))],
'east-hall':[S%('stairs-east',h(st(912),1141,1163))],
'warp-hall':[S%('stairs-platform',h((1132,1137,1142),1020,1028))],
'rift-hall':[
 '<circle id="ring-outer" data-layer="stairs" class="rm-s-stair" cx="1024" cy="1024" r="41"/>',
 S%('ring-inner','M1017,996 A29,29 0 1 0 1031,996'),
 S%('lift-dais','M1018,1005 A20,20 0 1 0 1030,1005'),
 '<circle id="lift-plate" data-layer="stairs" class="rm-s-stair" cx="1024" cy="1024" r="12"/>']+
 [f'<circle id="pillar-{n}" data-layer="landmarks" class="rm-f-ink" cx="{x}" cy="{y}" r="2.5"/>' for n,x,y in (('nw',1012,1012),('ne',1036,1012),('sw',1012,1036),('se',1036,1036))],
}
s=open('out/decor.svg').read()
for k,l in g.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>).*?</g>'%k,lambda m:m[1]+'\n'+'\n'.join(l)+'\n</g>',s,flags=re.S); assert n==1,k
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json'))
L=[l for l in d['labels'] if l['type']=='exit']
for l,off,dx in zip(L,(140,116),(-22,22)):
    l['arrow'].update(gap=50,length=56); l['label']['offset']=[dx,off]; l['label']['wrap']=280
L.append({"id":"lift.elevator","type":"door","anchor":{"map":[1024,1024]},
 "label":{"text":"Elevator","offset":[-66,-92],"align":"center"},
 "leader":{"points":[[-32,-71.2]],"shape":"straight","attach":"bottom","start":"dot"},
 "note":"brief: lift @094 at (1024, 1024), passage to 9/16; beside the hall, as no room is free of lines inside it"})
d['labels']=L
json.dump(d,open('out/labels.json','w'),indent=1)

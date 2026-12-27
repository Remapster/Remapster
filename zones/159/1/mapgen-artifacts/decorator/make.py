import json,math,re
g={}
def add(grp,s): g.setdefault(grp,[]).append(s)
def line(grp,i,x1,y1,x2,y2):
    add(grp,f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x1:g},{y1:g} L{x2:g},{y2:g}"/>')
def spread(a,b,n): return [round(a+(b-a)*k/(n-1),2) for k in range(n)]
def fan(grp,pre,c,wall,a0,a1,n):
    # rays from corner c to the wall polyline, between the two straight flights
    for k in range(1,n):
        a=math.radians(a0+(a1-a0)*k/n); dx,dy=math.cos(a),math.sin(a); best=None
        for (x1,y1),(x2,y2) in zip(wall,wall[1:]):
            ex,ey=x2-x1,y2-y1; den=dx*ey-dy*ex
            if abs(den)<1e-9: continue
            t=((x1-c[0])*ey-(y1-c[1])*ex)/den; u=((x1-c[0])*dy-(y1-c[1])*dx)/den
            if t>0 and -1e-6<=u<=1+1e-6 and (best is None or t<best): best=t
        line(grp,f'{pre}-fan{k}',round(c[0]+6*dx,1),round(c[1]+6*dy,1),round(c[0]+best*dx,1),round(c[1]+best*dy,1))
def flight(grp,pre,axis,a,b,n,lo,hi):
    for k,v in enumerate(spread(a,b,n),1):
        line(grp,f'{pre}{k}',*( (v,lo,v,hi) if axis=='x' else (lo,v,hi,v)))
flight('nw-exit','stair-nw-a','x',845,883,9,755,781)
fan('nw-exit','stair-nw',(883,781),[(883,755),(894,755),(901,757),(907,763),(909,770),(909,781)],-90,0,6)
flight('nw-exit','stair-nw-b','y',781,819,9,883,909)
flight('ne-exit','stair-ne-a','x',1357,1395,9,371,397)
fan('ne-exit','stair-ne',(1395,397),[(1395,371),(1407,371),(1414,373),(1419,378),(1421,386),(1421,397)],-90,0,6)
flight('ne-exit','stair-ne-b','y',397,435,9,1395,1421)
flight('jn-exit','stair-jn-a','y',845,883,9,1139,1165)
fan('jn-exit','stair-jn',(1165,883),[(1139,883),(1139,894),(1141,901),(1147,907),(1154,909),(1165,909)],180,90,6)
flight('jn-exit','stair-jn-b','x',1165,1203,9,883,909)
flight('west-passage','stair-w','x',595,619,6,1395,1421)
for k,(a,b) in enumerate([((769,1003),(796,976)),((772,1007),(799,980))],1):
    line('octagon-hall',f'stair-oct-w{k}',*a,*b); line('octagon-hall',f'stair-oct-e{k}',1664-a[0],a[1],1664-b[0],b[1])
P='class="rm-f-paper rm-s-decoration" data-layer="decorations"'
for k,(x,y,w,h) in enumerate([(809,991,13,8),(842,991,13,8),(780,1021,8,13),(876,1021,8,13),(809,1055,13,8),(842,1055,13,8)],1):
    add('octagon-hall',f'<rect id="plinth-{k}" {P} x="{x}" y="{y}" width="{w}" height="{h}"/>')
for k,(x,y) in enumerate([(797,1008),(867,1008),(832,1027),(797,1046),(867,1046)],1):
    add('octagon-hall',f'<circle id="pillar-{k}" {P} cx="{x}" cy="{y}" r="4"/>')
add('garden','<path id="garden-pond" class="rm-f-pond" data-layer="water" d="M742,1118 L794,1118 L806,1126 L819,1139 L826,1152 L826,1190 L819,1203 L819,1299 L800,1299 L794,1305 L742,1305 L736,1299 L717,1299 L717,1203 L710,1190 L710,1152 L717,1139 L730,1126 Z"/>')
add('west-passage','<use id="drop-west" href="#rm-one-way" data-layer="decorations" x="618" y="1388" width="112" height="40"/>')
s=open('decor.svg').read()
for grp,els in g.items():
    s,n=re.subn(rf'(<g id="{grp}"[^>]*>\n)',lambda m:m[1]+'\n'.join(els)+'\n',s); assert n==1,grp
open('out/decor.svg','w').write(s)
d=json.load(open('scratch/labels.placed.json'))
for l in d['labels']:
    if l['id'].endswith('z4f8'): gap,off=44,[-152,0]; n='not printed on the game map, which leaves this way out'
    else: gap,off=52,[0,-152]; n='gamemap: printed at (980, 580), once for this exit and the other one on the game map; they lie 384 px apart, so each has its own name (E-05)'
    l['arrow']['gap']=gap; l['label']['offset']=off
    l['note']=('exits: Yhoator Jungle, ' if 'z4f8' in l['id'] else '')+n+'; arrow starts where the drawn road ends'
json.dump(d,open('out/labels.json','w'),indent=2)

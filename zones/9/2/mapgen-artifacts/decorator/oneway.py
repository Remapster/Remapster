# 13 one-way doorways of decorator:one-way-doorways: prints AREA<TAB>elements
L=[('west',902,992,'e'),('west',902,1056,'e'),('west',864,1030,'s'),
('east',1158,992,'e'),('east',1146,1056,'w'),('east',1120,1018,'n'),('east',1184,1018,'n'),
('north',1018,864,'w'),('north',1056,902,'s'),('north',966,928,'e'),
('south',1018,1120,'w'),('south',1056,1158,'s'),('south',1082,1120,'w')]
g=lambda v:f'{v:.1f}'.removesuffix('.0')
n={}
for a,X,Y,d in L:
    n[a]=n.get(a,0)+1; i=f'oneway-{a}-{n[a]}'
    b=(X-1.5,Y-3.5,3,7) if d in 'ew' else (X-3.5,Y-1.5,7,3)
    x,y,r={'e':(X-5.8,Y-6.3,None),'s':(X,Y-12.1,(90,X,Y-5.8)),
           'w':(X+5.8,Y-6.3,(180,X+5.8,Y)),'n':(X,Y-.5,(270,X,Y+5.8))}[d]
    t=f' transform="rotate({r[0]} {g(r[1])} {g(r[2])})"' if r else ''
    print(f'{a}-rooms\t<rect id="{i}-bar" data-layer="decorations" class="rm-f-one_way" x="{g(b[0])}" y="{g(b[1])}" width="{b[2]}" height="{b[3]}"/>'
          f'<use id="{i}-arrow" data-layer="decorations" href="#rm-one-way" x="{g(x)}" y="{g(y)}" width="33.6" height="12"{t}/>')

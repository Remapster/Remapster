import re
D={'east-wing':[(1158,992,'E'),(1184,1030,'S'),(1146,1056,'W'),(1094,1056,'W')],
'south-wing':[(1056,1158,'S'),(1018,1184,'W'),(992,1146,'N'),(992,1094,'N')],
'west-wing':[(890,1056,'W'),(864,1018,'N'),(902,992,'E'),(954,992,'E')],
'north-wing':[(992,890,'N'),(1030,864,'E'),(1056,902,'S'),(1056,954,'S')]}
f=lambda v:f'{round(v,1):g}'
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<(rect|use) id="door-[^>]*/>\n','',s)
draw=open('drawing.svg').read()
n=0
for g,l in D.items():
    o=''
    for i,(X,Y,d) in enumerate(l,1):
        ends=[(X,Y-5),(X,Y+5)] if d in 'EW' else [(X-5,Y),(X+5,Y)]
        for e in ends:
            assert re.search(r'[ML]%d,%d(?=["\s])'%e,draw),(X,Y,e)
        x,y,w,h=(X-1.5,Y-3.5,3,7) if d in 'EW' else (X-3.5,Y-1.5,7,3)
        o+=f'<rect id="door-{g}-{i}-bar" data-layer="decorations" class="rm-f-one_way" x="{f(x)}" y="{f(y)}" width="{w}" height="{h}"/>\n'
        x,y,t={'E':(X-5.8,Y-6.3,None),'S':(X,Y-12.1,(90,X,Y-5.8)),'W':(X+5.8,Y-6.3,(180,X+5.8,Y)),'N':(X,Y-.5,(270,X,Y+5.8))}[d]
        tr=f' transform="rotate({" ".join(f(v) for v in t)})"' if t else ''
        o+=f'<use id="door-{g}-{i}-arrow" data-layer="decorations" href="#rm-one-way" x="{f(x)}" y="{f(y)}" width="33.6" height="12"{tr}/>\n'
        n+=1
    s,c=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+o,s); assert c==1
open(p,'w').write(s); print(n)

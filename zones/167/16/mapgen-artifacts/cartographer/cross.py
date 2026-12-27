import re
# (orientation, position along the way, area, side walls lo/hi, doorway lo/hi)
W=[('v',840,'north-halls',982,1002,986,992),('v',888,'north-halls',982,1002,992,998),
('v',968,'north-halls',918,938,928,934),('v',1000,'north-halls',918,938,922,928),('v',1032,'north-halls',918,938,922,928),('v',1080,'north-halls',918,938,928,934),
('h',840,'north-halls',1114,1126,1115,1120),('h',888,'north-halls',1114,1126,1120,1125),
('h',1032,'north-halls',794,806,795,800),('h',1080,'north-halls',794,806,800,805),
('v',648,'entrance-stairs',1114,1126,1115,1120),('v',696,'entrance-stairs',1114,1126,1120,1125),
('h',1160,'west-sewers',922,934,928,933),('h',1208,'west-sewers',922,934,923,928),
('h',1032,'east-sewers',1306,1318,1307,1312),('h',1080,'east-sewers',1306,1318,1312,1317),
('h',1224,'east-sewers',1114,1126,1115,1120),('h',1272,'east-sewers',1114,1126,1120,1125),
('v',1032,'west-sewers',986,998,992,997),('v',1080,'west-sewers',986,998,987,992),
('v',968,'west-sewers',1114,1126,1120,1125),('v',1016,'west-sewers',1114,1126,1115,1120),
('v',840,'west-sewers',1242,1254,1248,1253),('v',888,'west-sewers',1242,1254,1243,1248),
('v',1160,'east-sewers',1178,1190,1179,1184),('v',1208,'east-sewers',1178,1190,1184,1189)]
s=open('out/drawing.svg').read()
n=max(int(i) for i in re.findall(r'id="wall-(\d+)"',s)); ids=[]
for o,at,area,lo,hi,a,b in W:
    hall=hi-lo==20
    for p,q,L in [(lo,a,a-lo),(hi,b,hi-b)]:
        if L<2: continue            # the side wall is enough
        back=1 if hall and L>6 else 2   # the square end of the line reaches 1.5 px further
        e=q+(-back if q>p else back)
        pts=f'{at},{p} {at},{e}' if o=='v' else f'{p},{at} {e},{at}'
        n+=1; ids.append(f'wall-{n}')
        el=f'<polyline id="wall-{n}" data-layer="walls" class="rm-s-wall_built" points="{pts}"/>\n'
        g=s.index(f'<g id="{area}"'); c=s.index('</g>',g); s=s[:c]+el+s[c:]
open('out/drawing.svg','w').write(s); print(len(ids),ids[0],ids[-1])

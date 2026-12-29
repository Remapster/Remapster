import re
s=open('decor.svg').read()
R=lambda a,b,c,d:f"M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z"
W={'north-west-hall':R(648,744,888,984),
'north-chamber':R(904,744,1016,856)+' '+R(928,672,992,728),
'west-walk':"M776,1024 L800,1024 L800,1000 L864,1000 L864,1112 L800,1112 L800,1088 L776,1088 Z",
'west-chamber':R(648,1000,760,1112)+' '+R(576,1024,632,1088),
'middle-hall':R(904,872,1144,1112),
'north-east-chamber':R(1160,872,1272,984),
'north-east-walk':"M1288,896 L1312,896 L1312,872 L1376,872 L1376,960 L1288,960 Z "+R(1312,800,1376,856),
'east-chamber':R(1160,1000,1272,1112)+' '+R(1288,1024,1344,1088),
'south-west-hall':R(776,1128,1016,1368),
'south-walk':R(1032,1280,1144,1344),
'south-east-chamber':R(1160,1256,1272,1368),
'south-room':R(1032,1128,1144,1240)}
G={'north-chamber':R(913,669,951,675)+' '+R(969,669,1007,675),
'north-east-walk':R(1297,797,1335,803)+' '+R(1353,797,1391,803),
'west-chamber':R(573,1009,579,1047)+' '+R(573,1065,579,1103),
'east-chamber':R(1341,1009,1347,1047)+' '+R(1341,1065,1347,1103)}
for a,d in W.items():
    x=f'<path id="water.{a}" class="rm-f-water" data-layer="water" d="{d}"/>\n'
    if a in G: x+=f'<path id="gate.{a}" class="rm-f-ink" data-layer="landmarks" d="{G[a]}"/>\n'
    if a=='south-room':
        for i,u in enumerate(range(1250,1277,5)): x+=f'<path id="stair.south-room-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{u},1175 L{u},1193"/>\n'
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+x,s); assert n==1
open('out/decor.svg','w').write(s)

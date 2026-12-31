import re
p='out/decor.svg'; s=open(p).read()
st=lambda i,x1,y1,x2,y2:f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x1},{y1} L{x2},{y2}"/>'
h=[]
h.append('<path id="great-crystal" class="rm-s-building" data-layer="landmarks" d="M894,477 L876,454 L902,432 L936,440 L958,412 L998,424 L1034,406 L1060,432 L1096,426 L1124,450 L1106,478"/>')
for i,d in enumerate(["M902,432 L928,466 L913,491 M928,466 L894,477","M936,440 L928,466 L942,501","M958,412 L982,458 L942,501","M998,424 L982,458 L1030,506","M1034,406 L1044,460 L1030,506","M1060,432 L1044,460 L1063,498","M1096,426 L1080,462 L1063,498 M1080,462 L1106,478"],1):
    h.append(f'<path id="great-crystal-facet-{i}" class="rm-s-detail" data-layer="landmarks" d="{d}"/>')
n=0
for y in (510,606,702,798,894,990):
    for x in (913,1087):
        n+=1; h.append(f'<circle id="pillar-{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="{x}" cy="{y}" r="9"/>')
for i,y in enumerate((1048,1053,1058,1063,1068,1073),1): h.append(st(f'hall-stair-{i}',983,y,1017,y))
c=[(983,1096,1017,1096)]
c+=[(973,y,1027,y) for y in (1120,1139,1158,1178,1197,1216,1235,1254,1274,1293,1312,1331,1350)]
c+=[(x,1352,x,1406) for x in (1029,1048,1067,1086,1106,1125)]
c+=[(1127,y,1180,y) for y in (1408,1427,1446,1466,1485,1504,1523,1542,1562,1581)]
c=[st(f'corridor-step-{i}',*q) for i,q in enumerate(c,1)]
for g,b in (('hall',h),('corridor',c)):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(b)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)

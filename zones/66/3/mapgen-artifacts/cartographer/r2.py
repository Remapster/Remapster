import re
# plank box, gully under it (from the two height maps), axis h = plank runs east-west
P=[(937,791,950,796,940,947,'h'),(1099,791,1111,796,1101,1108,'h'),(921,812,926,825,813,823,'v'),(1122,812,1127,824,813,823,'v'),(809,855,822,860,812,819,'h'),
(812,930,825,935,814,823,'h'),(920,968,926,980,969,979,'v'),(1124,971,1129,983,973,980,'v'),(1096,994,1108,999,1097,1107,'h'),(937,996,949,1001,940,947,'h'),(984,1032,990,1044,1033,1043,'v'),
(1060,1035,1065,1047,1037,1044,'v'),(1032,1058,1044,1063,1033,1043,'h'),(1001,1060,1013,1065,1004,1011,'h'),
(971,1111,983,1116,973,980,'h'),(876,1112,888,1117,877,887,'h'),(855,1129,860,1141,1132,1139,'v'),(994,1132,1000,1144,1133,1143,'v'),(856,1160,862,1172,1161,1171,'v'),(996,1163,1001,1175,1165,1172,'v'),(968,1186,980,1191,969,979,'h'),(873,1188,885,1193,876,883,'h')]
t=open('scratch/r1.svg').read()
new={'north-court':[],'south-court':[]}; f,l=max(map(int,re.findall(r'id="floor-(\d+)',t))),max(map(int,re.findall(r'id="ledge-(\d+)',t)))
for x0,y0,x1,y1,a,b,ax in P:
    g=new['north-court' if y0<1080 else 'south-court']; f+=1
    g.append(f'<path id="floor-{f}" data-layer="floor-L1" class="rm-f-floor_built" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>')
    for q in (a,b):
        l+=1; p=f'{q},{y0} {q},{y1}' if ax=='h' else f'{x0},{q} {x1},{q}'
        g.append(f'<polyline id="ledge-{l}" data-layer="walls-hidden" class="rm-s-wall" points="{p}"/>')
for a,els in new.items():
    i=t.index(f'<g id="{a}"'); j=t.index('</g>',i); t=t[:j]+'\n'.join(els)+'\n'+t[j:]
t=t.replace('data-covered="no"','data-covered="yes"')
open('out/drawing.svg','w').write(t)

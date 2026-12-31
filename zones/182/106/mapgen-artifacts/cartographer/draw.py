import re
B,N='rm-s-wall_built','rm-s-wall'
# the rim, clockwise, in pieces that share end points: (area, id, class, points)
R=[
('north-east-landing','wall-t9741b',B,'850,675 1489,675'),
('north-east-landing','wall-t7babd',B,'1489,675 1489,829 1393,829'),
('north-east-landing','wall-t93005',N,'1393,829 1380,819 1374,816 1361,805 1348,803 1345,794 1338,790 1335,778'),
('north-east-landing','wall-t47aae',B,'1335,778 1335,701 1105,701'),
('main-platform','wall-t708ac',B,'1105,701 1105,767 1109,780 1117,791 1128,799 1141,803 1233,803'),
('main-platform','wall-t1c97b',B,'1233,803 1233,899'),
('main-platform','wall-te59cc',N,'1233,899 1230,906 1220,912 1207,912 1194,918 1188,925 1190,938 1182,957'),
('main-platform','wall-t117dc',B,'1182,957 1141,957 1128,962 1115,974 1105,993 1105,1023 1115,1042 1128,1054 1141,1059 1463,1059'),
('east-landing','wall-tb764e',B,'1463,1059 1463,1008 1465,993 1469,979 1476,965 1486,954 1497,944 1511,937 1525,933 1540,931 1617,931'),
('east-landing','wall-ta91ad',B,'1617,931 1617,1165'),
('east-landing','wall-auto1',B,'1617,1165 1606,1164 1602,1157 1591,1153'),
('east-landing','wall-tc8991',B,'1591,1153 1591,1085 1233,1085'),
('main-platform','wall-t05dc0',B,'1233,1085 1233,1132'),
('main-platform','wall-t1d29d',B,'1233,1132 1231,1149 1222,1176 1207,1193 1186,1207 1169,1213 1130,1213'),
('main-platform','wall-t59366',B,'1130,1213 1130,1251 1054,1251 1054,1213'),
('main-platform','wall-t34545',B,'1054,1213 1015,1213 998,1207 977,1193 962,1176 953,1149 951,1132'),
('main-platform','wall-t67c22',B,'951,1132 951,1121 946,1109 934,1095 915,1085 881,1085'),
('main-platform','wall-t6d91e',N,'881,1085 868,1075 860,1070 849,1061 836,1059 833,1050 826,1046 823,1034'),
('main-platform','wall-td3373',B,'823,1034 823,982'),
('main-platform','wall-t2d0be',N,'823,982 826,970 825,963 830,944 828,938 830,931 826,925 826,918 823,906'),
('main-platform','wall-tfa59f',B,'823,906 823,803 915,803'),
('main-platform','wall-t5f603',B,'915,803 928,799 939,791 947,780 951,767 951,701'),
('west-stair','wall-t76de0',B,'951,701 846,701'),
('west-stair','wall-tdfee7',B,'846,701 846,687 850,683 850,675'),
]
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
S=lambda ps:' '.join(f'{x},{y}' for x,y in ps)
for a,b in zip(R,R[1:]+R[:1]): assert P(a[3])[-1]==P(b[3])[0],(a[1],b[1])
rim=[p for r in R for p in P(r[3])[1:]]
D={r[1]:P(r[3]) for r in R}
basin=P('939,907 989,907 1001,919 1001,969 989,981 939,981 927,969 927,919')
F=[ # natural ground; those at the edge close along the wall's own points
('main-platform','floor-2',D['wall-t2d0be']+P('829,915 836,919 842,931 836,938 839,956 834,970')),
('main-platform','floor-3',D['wall-t6d91e']+P('836,1024 849,1021 856,1014 874,1020 881,1018 888,1021 893,1034 892,1047 887,1060 890,1075')),
('main-platform','floor-4',D['wall-te59cc']+P('1179,951 1172,944 1169,926 1172,908 1182,896 1194,893 1207,892 1220,890 1228,893')),
('north-east-landing','floor-5',D['wall-t93005']+P('1348,768 1361,765 1368,758 1386,764 1392,762 1399,765 1405,777 1404,786 1399,803 1402,816')),
]
A=[('main-platform','Main platform'),('west-stair','West stair'),('north-east-landing','North-east landing'),('east-landing','East landing')]
svg=open('drawing.svg').read(); out=[]
for a,n in A:
    e=[]
    if a=='main-platform':
        d='M'+S(rim)+'Z M'+S(basin)+'Z'
        e.append(f'<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_built" fill-rule="evenodd" d="{d}"/>')
    # earth goes after every laid floor, so it lies on top
    e+= [f'<polygon id="{i}" data-layer="floor-L0" class="rm-f-floor_field" points="{S(p)}"/>' for q,i,p in F if q==a]
    e+= [f'<polyline id="{"wall-1" if i=="wall-auto1" else i}" data-layer="walls" class="{c}" points="{p}"/>' for q,i,c,p in R if q==a]
    if a=='main-platform': e.append(f'<polygon id="wall-2" data-layer="walls" class="{B}" points="{S(basin)}"/>')
    out.append(f'<g id="{a}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>')
open('out/drawing.svg','w').write(svg.replace('</svg>','\n'.join(out)+'\n</svg>'))

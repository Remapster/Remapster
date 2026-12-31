p='out/drawing.svg'
s=open(p).read()
s=s[:s.index('</defs>')+7]
def L(t): return [tuple(map(int,q.split(','))) for q in t.split()]
def d(pts,z=False): return 'M'+' L'.join('%d,%d'%q for q in pts)+(' Z' if z else '')
north=L('976,931 984,926 1002,928 1008,933 1034,929 1043,935')
w1=L('976,931 979,960 978,992 974,998 943,999 909,1031 911,1064 914,1080 914,1193 945,1224 975,1226 979,1234')
w2=L('979,1234 976,1252 977,1286 973,1293 977,1320 977,1352 982,1384 988,1392 982,1418 982,1443')
e1=L('1043,935 1040,944 1042,968 1048,993 1072,1000 1104,1032 1104,1160 1102,1191 1077,1201 1071,1220 1050,1221 1042,1228')
e2=L('1042,1228 1041,1316 1034,1345 1037,1384 1036,1438')
step=L('982,1443 996,1441 1005,1446 1020,1438 1036,1438')
u=L('982,1443 980,1476 976,1512 978,1576 978,1640 1037,1640 1038,1576 1040,1544 1040,1512 1036,1438')
sw=L('976,931 966,922 970,912 979,902 979,872 972,840')
se=L('1043,935 1060,928 1062,908 1052,900 1043,872 1044,838')
lip=L('972,840 1006,837 1044,838')
def path(i,pts,cls='rm-s-wall',layer='walls',x='',z=False): return f'<path id="{i}" class="{cls}" data-layer="{layer}"{x} d="{d(pts,z)}"/>\n'
def fl(i,pts): return path(i,pts,'rm-f-floor_field','floor-L0',z=True)
U=' data-unreached="1"'
s+='\n<g id="arena" data-name="Arena">\n'+fl('floor-1',north+e1[1:]+e2[1:]+step[::-1][1:]+w2[::-1][1:]+w1[::-1][1:-1])
s+=path('ledge-te9abb',north)+path('wall-ta733d',w1)+path('wall-t67857',w2)+path('wall-t6f873',e1)+path('wall-ta520a',e2)+path('ledge-1',step)+'</g>\n'
s+='<g id="south-tunnel" data-name="South tunnel">\n'+fl('floor-2',u+step[::-1][1:-1])+path('wall-t7af61',u,x=U)+'</g>\n'
s+='<g id="north-shelf" data-name="North shelf">\n'+fl('floor-3',sw+lip[1:]+se[::-1][1:]+north[::-1][1:-1])+path('wall-tf97d0',sw,x=U)+path('wall-1',se,x=U)+path('ledge-2',lip,x=U)+'</g>\n</svg>\n'
open(p,'w').write(s)

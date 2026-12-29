import re
src=open('out/drawing.svg').read()
head=src[:src.index('</defs>')+7]
F='rm-f-floor_built'
G=[]
n=[0];m=[0]
def d(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def area(id,name,floor,walls,ctx=()):
    m[0]+=1; M=m[0]
    o=[f'<g id="{id}" data-name="{name}">']
    o.append(f'<path id="floor-{M}" class="{F}" data-layer="floor-L0" d="{d(floor,1)}"/>')
    for i,c in enumerate(ctx): o.append(f'<path id="floor-{M+100}" class="{F}" data-layer="context" data-covered="no" d="{d(c,1)}"/>')
    for i,p in walls:
        if i is None: n[0]+=1; i=f'wall-{n[0]}'
        elif i=='LEDGE': i='ledge-tfda51'
        else: i='wall-t'+i
        o.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(p)}"/>')
    G.append('\n'.join(o+['</g>']))
def octo(cx,cy): return P(cx,cy,a,b,c,e,f,g,h,k)
def P(cx,cy,*o): return [(cx+x,cy+y) for x,y in o]
# octagon corners; door ends stand 2 px inside the corridor's mouth
a,b,c,e,f,g,h,k=[(-9,-27),(9,-27),(27,-9),(27,9),(9,27),(-9,27),(-27,9),(-27,-9)]
N1,N2=(-7,-27),(7,-27);E1,E2=(27,-7),(27,7);S1,S2=(7,27),(-7,27);W1,W2=(-27,7),(-27,-7)
def box(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]

area('big-hall','Big hall',
 [(777,873),(816,873),(841,886),(879,886),(904,873),(943,873),(943,911),(930,937),(930,985),(905,1010),(889,1026),(841,1026),(816,1039),(777,1039),(777,1000),(790,975),(790,937),(777,912)],
 [('28347',[(777,885),(777,873),(816,873),(841,886),(879,886),(904,873),(943,873),(943,885)]),
  ('403b4',[(777,899),(777,912),(790,937),(790,975),(777,1000),(777,1039),(789,1039)]),
  (None,[(943,899),(943,911),(930,937),(930,985),(914,1001)]),
  (None,[(803,1039),(816,1039),(841,1026),(889,1026),(905,1010)]),
  ('LEDGE',[(857,1026),(857,953),(930,953)])])
area('north-west-chamber','North-west chamber',octo(732,828),[('1b2fc',P(732,828,S2,g,h,k,a,b,c,e,f,S1))])
area('west-corridor','West corridor',[(723,855),(741,855),(741,883),(777,883),(777,901),(723,901)],
 [('89a41',[(723,855),(723,901),(777,901)]),('8c09f',[(741,855),(741,883),(777,883)])])
area('east-corridor','East corridor',box(943,883,1025,901),
 [('8a2e5',[(943,883),(1025,883)]),('40652',[(943,901),(1025,901)])])
area('chamber-east-of-hall','Chamber east of the hall',octo(1052,892),
 [('44d06',P(1052,892,W2,k,a,b,c,e,f,S1)),('85c42',P(1052,892,W1,h,g,S2))])
area('bent-corridor','Bent corridor',[(1043,919),(1061,919),(1061,947),(1089,947),(1089,965),(1043,965)],
 [('dbd4e',[(1061,919),(1061,947),(1089,947)]),('65ff5',[(1043,919),(1043,965),(1089,965)])])
area('ring-north-west','Ring, north-west chamber',octo(1116,956),
 [('72a4b',P(1116,956,W2,k,a,b,c,E1)),('76ab8',P(1116,956,W1,h,g,S2)),('655d2',P(1116,956,E2,e,f,S1))])
area('ring-north','Ring, north corridor',box(1143,947,1217,965),
 [('99091',[(1143,947),(1217,947)]),('bd8e0',[(1143,965),(1217,965)])])
area('ring-north-east','Ring, north-east chamber',octo(1244,956),
 [(None,P(1244,956,W2,k,a,N1)),(None,P(1244,956,N2,b,c,e,f,S1)),('f7196',P(1244,956,W1,h,g,S2))])
area('north-east-corridor','North-east corridor',[(1235,883),(1348,883),(1348,901),(1253,901),(1253,929),(1235,929)],
 [('d21ae',[(1235,929),(1235,883),(1348,883),(1348,886)]),('cbfd7',[(1253,929),(1253,901),(1348,901),(1348,898)]),(None,[(1348,883),(1352,883)]),(None,[(1348,901),(1352,901)])],
 [box(1348,883,1384,901)])
area('ring-west','Ring, west corridor',box(1107,983,1125,1057),
 [('09197',[(1107,983),(1107,1057)]),('62897',[(1125,983),(1125,1057)])])
area('ring-east','Ring, east corridor',box(1235,983,1253,1057),
 [('e2e56',[(1235,983),(1235,1057)]),('2b10b',[(1253,983),(1253,1057)])])
area('ring-south-west','Ring, south-west chamber',octo(1116,1084),
 [('aa1d5',P(1116,1084,N1,a,k,h,g,f,e,E2)),('3ff5c',P(1116,1084,N2,b,c,E1))])
area('ring-south','Ring, south corridor',box(1143,1075,1217,1093),
 [('755ef',[(1143,1075),(1217,1075)]),('58220',[(1143,1093),(1217,1093)])])
area('ring-south-east','Ring, south-east chamber',octo(1244,1084),
 [('14f3a',P(1244,1084,W2,k,a,N1)),('99caf',P(1244,1084,N2,b,c,e,f,S1)),(None,P(1244,1084,S2,g,h,W1)),(None,[(1235,1111),(1235,1115)]),(None,[(1253,1111),(1253,1115)])],
 [box(1235,1111,1253,1147)])
area('south-chamber','South chamber',octo(860,1148),
 [(None,P(860,1148,W2,k,a,b,c,E1)),(None,P(860,1148,W1,h,g,S2)),(None,P(860,1148,S1,f,e,E2)),(None,[(851,1175),(851,1179)]),(None,[(869,1175),(869,1179)])],
 [box(851,1175,869,1211)])
area('south-west-corridor','South-west corridor',[(787,1039),(805,1039),(805,1139),(833,1139),(833,1157),(787,1157)],
 [('0871c',[(787,1039),(787,1157),(833,1157)]),('abdd7',[(805,1039),(805,1139),(833,1139)])])
area('south-east-corridor','South-east corridor',[(914,997),(933,1016),(933,1157),(887,1157),(887,1139),(915,1139),(915,1024),(901,1010)],
 [('83411',[(903,1012),(915,1024),(915,1139),(887,1139)]),('a7180',[(916,999),(933,1016),(933,1157),(887,1157)])])
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(G)+'\n</svg>\n')

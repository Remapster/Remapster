import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
M=lambda pts:[(2112-x,y) for x,y in pts]
D=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
rev=lambda p:p[::-1]
# --- inner lines (where people are stopped), west side; the east is the mirror image
rampW=P('1030,203 1030,370 1011,370 1011,338')
nw=P('979,350 979,414 576,414')
sw=P('557,466 774,466 774,619')
mid=P('890,722 1030,722 1030,875 1005,875 975,878 946,887')
arc2=P('919,901 896,920 877,943'); arc3=P('863,970 854,999 851,1029 811,1029')
gate=P('774,1080 867,1080 867,1070 892,1070 892,1080 984,1080 984,1070 1028,1070 1028,1094 1011,1094 1011,1171 1024,1171 1024,1277')
bridge=P('1005,1490 1024,1490 1024,1618 1005,1618')
# --- broken rims
north=P('1011,222 1016,205 1030,203 1056,194 1082,190 1095,191 1101,197')
endW=P('582,395 581,406 576,414 573,430 560,440 563,454 557,466 557,485')
endE=P('1555,395 1555,414 1549,426 1552,440 1539,450 1539,458 1530,466 1530,485')
brkW=P('774,619 800,628 813,635 838,632 851,645 864,670 864,696 877,715 890,722')
brkE=P('1338,606 1331,619 1318,632 1312,645 1299,657 1287,696 1268,702 1261,715 1236,722')
terW=P('811,1029 807,1042 800,1054 787,1057 774,1070 774,1080')
midW=P('1024,1277 1005,1278 979,1272 965,1267 928,1276 902,1268 877,1274 869,1280 851,1285 839,1298 834,1310 828,1336 834,1362 828,1369 833,1387 835,1413 844,1423 851,1438 892,1453 904,1465 943,1479 954,1481 979,1473 996,1481 1005,1490')
midE=P('1088,1276 1107,1269 1133,1264 1166,1272 1203,1260 1236,1268 1248,1281 1274,1295 1282,1298 1286,1308 1281,1326 1284,1337 1278,1353 1275,1362 1278,1387 1275,1406 1277,1413 1269,1423 1261,1438 1236,1445 1221,1449 1210,1457 1198,1458 1184,1476 1172,1472 1158,1478 1143,1474 1116,1481 1107,1490')
south=P('1005,1618 992,1627 970,1627 954,1643 928,1651 911,1668 909,1683 902,1694 902,1720 911,1736 906,1745 908,1762 903,1771 909,1797 919,1806 928,1822 945,1833 954,1843 962,1841 979,1850 1005,1848 1043,1842 1056,1847 1082,1843 1122,1844 1133,1848 1158,1842 1163,1832 1184,1823 1188,1812 1204,1797 1201,1788 1203,1771 1210,1746 1207,1733 1209,1712 1210,1694 1202,1681 1202,1669 1184,1653 1158,1643 1133,1637 1107,1618')
# --- outer edge of the narrow ledge beyond the parapets, nobody gets there
oN=P('1011,338 1011,222'); oN2=P('1011,320 1005,318 992,321')
oNW=P('966,350 964,370 960,397 948,400 922,395 878,399 800,395 775,402 750,395 724,402 698,395 637,396 609,402 582,395')
oSW=P('557,485 698,485 724,478 756,486 762,517 755,542 755,594 757,613 774,619')
oM=P('890,722 887,729 889,743 954,741 980,734 1005,741 1014,742 1018,758 1018,785 1011,808 1011,856 973,856 942,874')
oA=P('908,887 880,921 866,934'); oB=P('845,966 832,997 832,1010 807,1010 811,1029')
oS=P('1005,1490 1005,1504 1011,1525 1011,1582 1005,1602 1005,1618')
oNE=M(oNW)[:-1]+[(1555,395)]
oSE=[(1530,485)]+M(oSW)[1:-1]+[(1338,606)]
oSE=[p if p!=(1355,613) else (1359,607) for p in oSE if p!=(1357,594)]
oME=M(oM); oME[0]=(1236,722)
# --- towers astride the parapet, and pillars
tN=P('954,312 992,312 992,338 979,338 979,350 954,350'); tA=P('903,877 935,860 946,887 919,901'); tB=P('854,928 836,961 863,970 877,943')
def sq(x,y,X,Y): return [(x,y),(X,y),(X,Y),(x,Y)]
pil={'north-terrace':[('wall-t04687',sq(928,549,947,568)),('wall-t056c1',sq(1165,549,1184,568))],
 'middle-arena':[('wall-t74c39',sq(958,1389,978,1408)),('wall-t2ea3d',sq(1137,1389,1156,1408))],
 'south-arena':[('wall-tb4755',sq(958,1726,978,1745)),('wall-t5126c',sq(1137,1726,1156,1745))]}
out={k:[] for k in ('north-terrace','half-terrace','gate','middle-arena','south-arena')}
def fl(a,pts,cls='rm-f-floor_built',holes=()):
    out[a].append(f'<path id="FLOOR" data-layer="floor-L0" class="{cls}" fill-rule="evenodd" d="{D(pts,1)}{"".join(" "+D(h,1) for h in holes)}"/>')
def w(a,i,pts,built=True,pale=False,z=False):
    out[a].append(f'<path id="{i}" data-layer="walls" class="rm-s-wall{"_built" if built else ""}"{" data-unreached=\"1\"" if pale else ""} d="{D(pts,z)}"/>')
def dd(p):
    r=[]
    for q in p:
        if not r or r[-1]!=q: r.append(q)
    return r
# floors: north terrace down to y 800, half terrace to the gate, gate + bridge, arenas
cut=[(1011,808),(1101,808)]
nf=(rev(oNW)+P('954,350 954,312 992,312 992,321 1005,318 1011,320')+north+M(P('1011,320 1005,318 992,321 992,312 954,312 954,350'))+oNE
   +endE+oSE[1:]+brkE+oME[:oME.index((1101,808))+1]+rev(oM[:oM.index((1011,808))+1])+rev(brkW)+rev(oSW)+rev(endW))
fl('north-terrace',dd(nf),holes=[tN,M(tN)]+[p for _,p in pil['north-terrace']])
kW=oM[oM.index((1011,808)):]+P('935,860 903,877')+oA+P('854,928 836,961')+oB+terW+gate[1:gate.index((1028,1070))+1]
fl('half-terrace',dd(rev(M(kW))[::1]+kW),holes=[tA,tB,M(tA),M(tB)])
g=gate[gate.index((1028,1070)):]
fl('gate',dd(g+[(1088,1277)]+rev(M(g))[1:]))
fl('middle-arena',dd(midW+oS[1:3]+[(1101,1525)]+rev(M(oS[:2]))+rev(midE)),holes=[p for _,p in pil['middle-arena']])
fl('south-arena',dd(oS[2:]+south[1:]+M(oS[2:])[::-1]),holes=[p for _,p in pil['south-arena']])
def between(l,a,b): return l[l.index(a):l.index(b)+1]
F='rm-f-floor_field'
fl('north-terrace',brkW+P('901,708 908,695 903,672 902,640 896,618 902,593 890,593 878,606 865,598 852,600 838,594 825,594 800,600 790,612'),F)
fl('north-terrace',brkE+P('1216,695 1210,670 1197,655 1209,617 1203,607 1210,593 1236,581 1260,584 1287,593 1312,587 1325,592'),F)
fl('middle-arena',between(midW,(869,1280),(943,1479))+P('928,1464 897,1447 891,1424 885,1402 877,1387 885,1376 889,1362 886,1348 876,1336 856,1310 862,1298'),F)
fl('middle-arena',between(midE,(1107,1269),(1274,1295))+P('1260,1310 1210,1322 1184,1335 1160,1326 1148,1312 1122,1285 1112,1279'),F)
fl('middle-arena',between(midE,(1278,1353),(1236,1445))+P('1240,1430 1243,1412 1252,1396 1249,1388 1257,1380 1262,1360'),F)
fl('south-arena',between(south,(954,1643),(902,1694))+P('928,1676 950,1664'),F)
fl('south-arena',between(south,(1005,1848),(1209,1712))+P('1201,1720 1186,1746 1160,1768 1142,1787 1120,1784 1092,1784 1062,1806 1046,1818 1028,1838'),F)
# walls
N,H,G,A,S='north-terrace','half-terrace','gate','middle-arena','south-arena'
w(N,'wall-te6fc3',oN,pale=True); w(N,'wall-t9854a',M(oN)[:-1]+[(1101,197)],pale=True)
w(N,'w',oN2,False,True); w(N,'w',M(oN2),False,True)
w(N,'wall-t1420e',oNW,False,True); w(N,'wall-t05892',oNE,False,True)
w(N,'wall-t61375',oSW,False,True); w(N,'wall-t3da17',oSE,False,True)
i=oM.index((1011,808))
w(N,'wall-t4ebbc',oM[:i+1],False,True); w(N,'wall-tc98d5',oME[:i+1],False,True)
w(H,'wall-t13148',oM[i:],True,True); w(H,'wall-t76292',oME[i:],True,True)
w(H,'w',oA,True,True); w(H,'w',M(oA),True,True)
w(H,'wall-te59e0',oB,True,True); w(H,'wall-t0f7db',M(oB),True,True)
w(N,'wall-t28165',rampW); w(N,'wall-t41580',[(1082,190)]+M(rampW)[1:])
w(N,'wall-t2faa8',P('1011,338 992,338')); w(N,'wall-t46e5b',M(P('1011,338 992,338')))
w(N,'wall-t631e4',nw); w(N,'wall-t79903',M(nw)[:-1]+[(1555,414)])
w(N,'wall-t229ac',sw); w(N,'wall-t3e5e3',P('1530,466 1338,466 1338,606'))
w(N,'wall-t17cc8',between(endW,(576,414),(557,466)),False); w(N,'wall-td38fc',between(endE,(1555,414),(1530,466)),False)
w(N,'w',between(north,(1030,203),(1082,190)),False)
LATE=[endW[:3],endW[-2:],endE[:2],endE[-2:],north[:3],between(north,(1082,190),(1101,197))]
w(N,'wall-te898a',brkW,False); w(N,'wall-t73593',brkE,False)
k=P('1030,808')
w(N,'wall-t0ea26',mid); w(N,'wall-tef456',[(1236,722)]+M(mid[1:]))
w(H,'wall-t3af23',arc2); w(H,'wall-t59d54',M(arc2)); w(H,'wall-t7112a',arc3); w(H,'wall-tda52e',M(arc3))
w(H,'wall-ta8e4b',terW,False); w(H,'wall-t1b9f0',M(terW),False)
j=gate.index((1028,1070))
w(H,'wall-t95a72',gate[:j+1]); w(H,'wall-tf99c3',M(gate[:j+1]))
w(G,'wall-t30c82',gate[j:]); w(G,'wall-tb3a23',M(gate[j:-1])+[(1088,1276)])
for n,t in ((N,tN),(H,tA),(H,tB)):
    w(n,'w',t,z=True); w(n,'w',M(t),z=True)
w(A,'wall-te0513',midW,False); w(A,'wall-tc7559',midE,False)
w(S,'wall-t6b303',south,False)
w(S,'w',oS,False,True); w(S,'w',M(oS),False,True); w(S,'wall-t74e31',bridge); w(S,'wall-t0a2b4',M(bridge))
for a,l in pil.items():
    for i,p in l: w(a,i,p,z=True)
for p in LATE: w(N,'late',p,False,True)
names={N:'North Terrace',H:'Half-Round Terrace',G:'Gate',A:'Middle Arena',S:'South Arena'}
f=n=late=0; body=''
for a,l in out.items():
    body+=f'<g id="{a}" data-name="{names[a]}">\n'
    for e in l:
        if '"FLOOR"' in e: f+=1; e=e.replace('"FLOOR"',f'"floor-{f}"')
        if 'id="w"' in e: n+=1; e=e.replace('id="w"',f'id="wall-{n}"')
        if 'id="late"' in e: late+=1; e=e.replace('id="late"',f'id="wall-{13+late}"')
        body+=e+'\n'
    body+='</g>\n'
s=open('drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n</svg>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(f,n)

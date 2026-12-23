import re,subprocess,numpy as np
def cc(c1,r1,c2,r2):
    c1=np.array(c1,float);c2=np.array(c2,float);d=c2-c1;D=np.hypot(*d);a=(r1*r1-r2*r2+D*D)/2/D;h=(r1*r1-a*a)**.5
    p=c1+a*d/D;n=np.array([-d[1],d[0]])/D
    return [tuple(int(round(v)) for v in q) for q in (p+h*n,p-h*n)]
C=(1235,605);RO=197;RI=175;RS=(1449,282);WA=(1362,312)
oE,oW=cc(C,RO,RS,418); iE,iW=cc(C,RI,RS,418)
wW=[p for p in cc(C,RO,WA,432) if p[0]<1200][0]
print(oE,oW,iE,iW,wW)
def onarc(c,r,y): return int(round(c[0]-(r*r-(y-c[1])**2)**.5))
P=lambda id,layer,cls,d:f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>'
B='rm-s-building';D='rm-s-decoration'
S={
'north-hall':[
 P('ring.tower-outer-w','landmarks',B,f'M1122,766 A{RO},{RO} 0 0 1 {oW[0]},{oW[1]}'),
 P('ring.tower-outer-e','landmarks',B,f'M1217,801 A{RO},{RO} 0 0 0 {oE[0]},{oE[1]}'),
 P('ring.tower-inner-w','landmarks',B,f'M1133,747 A{RI},{RI} 0 0 1 {iW[0]},{iW[1]}'),
 P('ring.tower-inner-e','landmarks',B,f'M1190,779 A{RI},{RI} 0 0 0 {iE[0]},{iE[1]}'),
 P('ring.upper','landmarks',B,f'M{onarc(WA,432,256)},256 A432,432 0 0 0 {wW[0]},{wW[1]}'),
 P('ring.residential-w','landmarks',B,f'M{onarc(RS,418,256)},256 A418,418 0 0 0 1227,636'),
 P('ring.residential-e','landmarks',B,'M1248,648 A418,418 0 0 0 1690,624'),
 P('hall.square','decorations',D,'M1213,671 L1225,678 L1219,690 L1207,683 Z')],
'plaza':[
 P('gate.north-arch','landmarks',D,'M1157,760 L1176,771'),
 P('fountain','landmarks',B,'M1093,798 L1114,802 L1116,823 L1097,832 L1083,816 Z'),
 P('fountain.inner','landmarks',D,'M1096,807 L1107,808 L1108,820 L1098,824 L1090,815 Z'),
 P('hedge.square','decorations','rm-s-detail rm-f-vegetation','M1087,771 L1116,787 L1113,792 L1091,780 L1065,824 L1086,836 L1083,841 L1056,826 Z'),
 P('chamber.block','landmarks','rm-f-building','M1034,823 L1078,849 L1043,909 L999,884 Z')],
'street':[
 P('auction.room','landmarks',D,'M1130,883 L1121,878 L1072,962'),
 P('pier.north','landmarks',B,'M1029,938 L1018,956'),
 P('pier.middle','landmarks',B,'M940,1092 L928,1112'),
 P('pier.south','landmarks',B,'M850,1247 L839,1266'),
 P('gate.north-bar','landmarks',D,'M1044,947 L1073,964 M1041,963 L1059,974'),
 P('gate.south-bar','landmarks',D,'M865,1256 L894,1274 M862,1273 L880,1284')],
'walkway':[
 P('bar.north','landmarks',D,'M1092,975 L1110,985 M1082,993 L1100,1003'),
 P('bar.middle','landmarks',D,'M1003,1130 L1021,1140 M990,1152 L1008,1162'),
 P('bar.south','landmarks',D,'M913,1285 L931,1295 M903,1303 L920,1313'),
 P('stall.arcade','decorations',D,'M892,1309 L884,1304 L866,1335 L874,1340 M875,1320 L883,1324')],
'south-gate':[
 P('gate.outer-bar','landmarks',D,'M783,1413 L798,1424 M743,1481 L760,1490'),
 P('gate.towers-inner','landmarks',D,'M771,1406 L732,1474 M809,1430 L771,1497')],
'room-454':[P('stalls.454','decorations','rm-s-detail','M878,1456 L903,1471 M870,1470 L895,1485 M868,1486 L888,1498')],
'room-459':[P('counter.459','decorations','rm-s-detail rm-f-canopy','M1028,1194 L1033,1197 L1014,1229 L1009,1226 Z')],
}
s=subprocess.run(['git','show','1f7de76:./out/decor.svg'],capture_output=True,text=True).stdout or open('decor.svg').read()
for a,els in S.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%re.escape(a),lambda m:m[1]+'\n'.join(els)+'\n',s);assert n==1,a
open('out/decor.svg','w').write(s)

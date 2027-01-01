"""Cut the three pools out of floor-1 and draw their shores (ticket-2026-12-31)."""
import re
from shapely.geometry import Polygon
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
d=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
s=open('drawing.svg').read()
def pts(i): return P(re.search(rf'id="{i}"[^>]* d="M([^"Z]+)',s).group(1).replace(' L',' '))
def setd(i,p,z=''):
    global s
    s=re.sub(rf'(id="{i}"[^>]* d=")[^"]*',lambda m:m.group(1)+d(p)+z,s)
# junctions put into the walls (they lie on the line)
INS={'wall-ta77b8':['1052,699'],'wall-t9eec7':['1109,820'],'wall-ta40eb':['762,1222','757,1217'],
     'wall-t74260':['1018,1339'],'wall-t09eb7':['997,1225'],'wall-t908f3':[]}
E0=[];new={}
def insert(p,q):
    best=min(range(len(p)-1),key=lambda k:abs(((q[0]-p[k][0])**2+(q[1]-p[k][1])**2)**.5+((q[0]-p[k+1][0])**2+(q[1]-p[k+1][1])**2)**.5-((p[k+1][0]-p[k][0])**2+(p[k+1][1]-p[k][1])**2)**.5))
    return p[:best+1]+[q]+p[best+1:]
fl=pts('floor-1')
for w,l in INS.items():
    p=pts(w)
    for q in sum(map(P,l),[]): p=insert(p,q); fl=insert(fl,q)
    setd(w,p); new[w]=p
S={ # shores
'n-passage':('north-cavern','1052,699 1043,698 1035,696 1028,698 1023,704 1023,709 1029,715 1035,725 1033,728 1025,730'),
'n-bank-n':('north-cavern','1078,715 1080,720 1090,722 1099,727 1107,725 1114,718 1119,704'),
'n-main':('north-cavern','1146,709 1145,718 1148,729 1145,737 1137,747 1127,754 1118,751 1114,758 1124,760 1127,772 1119,785 1108,794 1111,799 1121,800 1131,809 1132,814 1121,821'),
'n-bank-s':('north-cavern','1109,820 1107,814 1103,807 1097,808 1093,814 1086,814 1077,810 1072,813'),
's-main':('south-cavern','997,1225 1003,1231 1004,1235 1002,1239 993,1248 982,1250 980,1254 990,1264 998,1277 998,1284 996,1289 987,1288 986,1295 991,1298 997,1295 1008,1301 1017,1310 1020,1319 1017,1330 1018,1339'),
's-bank-s':('south-cavern','990,1342 988,1331 980,1323 973,1321 966,1323 962,1326 953,1326 942,1323'),
's-bank-n':('south-cavern','934,1213 937,1219 953,1232 964,1234 969,1240 976,1240 980,1232 990,1228'),
't-bank-s':('southwest-tunnel','909,1284 914,1283 913,1273 907,1261 884,1248 877,1242 868,1239 858,1232 839,1227 800,1227 787,1222 780,1224 768,1220 762,1222'),
't-bank-w':('southwest-tunnel','757,1217 754,1208 761,1191 759,1184 761,1177 756,1165 757,1152'),
't-cut':('southwest-tunnel','757,1152 780,1152'),
't-bank-n1':('southwest-tunnel','780,1152 780,1166 781,1175'),
't-bank-n2':('southwest-tunnel','779,1189 782,1197 785,1202'),
't-bank-n3':('southwest-tunnel','806,1203 814,1204 840,1205 858,1208 877,1218 890,1222 896,1222 903,1217'),
}
BEND='1063,934 1064,940 1058,947 1054,954 1048,959 1042,960 1037,966 1034,973 1030,980 1024,986 1018,990 1011,991 1004,990 997,985 999,980 1005,979 1011,973 1011,966 1006,958 1001,951 1005,946 1014,941 1024,939 1036,942 1043,941 1050,935'
# walk a stretch of the floor outline from a to b (the way its points run)
def along(a,b):
    a,b=P(a)[0],P(b)[0]; i=fl.index(a); o=[a]
    while o[-1]!=b: i=(i+1)%len(fl); o.append(fl[i])
    return o
def soft(p,closed=False):
    # cut each corner once, so that the shore bends softly; whole px
    o=[] if closed else [p[0]]
    n=len(p)
    for i in range(n) if closed else range(1,n-1):
        a,b,c=p[i-1],p[i],p[(i+1)%n]
        for q in (a,c):
            t=(round(b[0]+(q[0]-b[0])*.25),round(b[1]+(q[1]-b[1])*.25))
            if not o or o[-1]!=t: o.append(t)
    if not closed: o.append(p[-1])
    return o
Q={k:soft(P(v[1])) for k,v in S.items()}
BP=soft(P(BEND),True)
L1=pts('ledge-ta100d.1'); L2=pts('ledge-ta100d.2')
def ring(*parts):
    o=[]
    for p in parts:
        for q in p:
            if not o or o[-1]!=q:o.append(q)
    return o[:-1] if o[0]==o[-1] else o
n_shelf=ring(Q['t-bank-n1'],L1[1:],Q['t-bank-n2'],L2[:L2.index((806,1203))+1],Q['t-bank-n3'])
F=[('north-cavern','passage',ring(along('1025,730','1052,699'),Q['n-passage'])),
 ('north-cavern','bank-1',ring(along('1078,715','1119,704'),Q['n-bank-n'][::-1])),
 ('north-cavern','bank-2',ring(along('1109,820','1072,813'),Q['n-bank-s'][::-1])),
 ('south-cavern','bank-3',ring(along('990,1342','942,1323'),Q['s-bank-s'][::-1])),
 ('south-cavern','bank-4',ring(along('934,1213','990,1228'),Q['s-bank-n'][::-1])),
 ('southwest-tunnel','bank-5',ring(along('909,1284','762,1222'),Q['t-bank-s'][::-1])),
 ('southwest-tunnel','bank-6',ring(along('757,1217','750,1152'),Q['t-bank-w'][::-1])),
 ('southwest-tunnel','bank-7',ring(along('786,1152','903,1217'),n_shelf[::-1]))]
main=ring(along('1146,709','1018,1339'),Q['s-main'][::-1],along('997,1225','1121,821'),Q['n-main'][::-1])
setd('floor-1',main,' Z '+d(BP)+' Z')
s=s.replace('id="floor-1" class="rm-f-floor_field"','id="floor-1" class="rm-f-floor_field" fill-rule="evenodd"')
def put(area,line,first=False):
    global s
    a=s.index(f'<g id="{area}"'); e=s.index('\n',a) if first else s.index('\n</g>',a)
    s=s[:e]+'\n'+line+s[e:]
for a,i,p in F:
    assert Polygon(p).is_valid,i
    put(a,f'<path id="floor-{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{d(p)} Z"/>',True)
for k,(a,_) in S.items(): put(a,f'<path id="shore-{k}" class="rm-s-water_edge" data-landing="1" data-layer="walls" d="{d(Q[k])}"/>')
put('tunnel',f'<path id="shore-bend" class="rm-s-water_edge" data-landing="1" data-layer="walls" d="{d(BP)} Z"/>')
assert Polygon(main,[BP]).is_valid
N={k:f'wall-{n+3}' for n,k in enumerate(S)}
for k,v in N.items(): s=s.replace(f'"shore-{k}"',f'"{v}"')
s=s.replace('"shore-bend"',f'"wall-{len(S)+3}"')
for n,(_,i,_p) in enumerate(F): s=s.replace(f'"floor-{i}"',f'"floor-{n+5}"')
open('out/drawing.svg','w').write(s)
A=Polygon(fl).area; B=Polygon(main,[BP]).area+sum(Polygon(p).area for *_,p in F)
print('water cut, sq yalm',round((A-B)/10.24), 'bend',round(Polygon(BP).area/10.24))

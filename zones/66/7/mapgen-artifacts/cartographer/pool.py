import re,math,sys
from shapely.geometry import Polygon
p='out/drawing.svg'; s=open(p).read()
m=re.search(r'M999,1204 [^Z]*Z',s); old=m.group(0)
O=[tuple(map(int,a)) for a in re.findall(r'(\d+),(\d+)',old)]
# control points: old corners, near-doubles merged, a little outward at the sharp corners
C=[(998,1203),(1010,1203),(1011,1190),(1036,1189),(1047,1196),(1057,1205),(1065,1195),(1077,1184),(1074,1173),(1061,1158),(1061,1140),(1075,1140),(1076,1126),(1100,1126),(1101,1139),(1114,1140),(1114,1157),(1099,1174),(1097,1183),(1100,1194),(1114,1211),(1114,1229),(1101,1230),(1100,1242),(1082,1242),(1068,1228),(1056,1223),(1044,1231),(1029,1242),(1011,1242),(1010,1229),(998,1229)]
n=len(C); mid=lambda a,b:(round((a[0]+b[0])/2),round((a[1]+b[1])/2))
S=mid(C[-1],C[0]); d=f'M{S[0]},{S[1]}'; P=[]; q=S
for i in range(n):
    e=mid(C[i],C[(i+1)%n]); c=C[i]
    d+=f' Q{c[0]},{c[1]} {e[0]},{e[1]}'
    P+=[((1-t)**2*q[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*q[1]+2*t*(1-t)*c[1]+t*t*e[1]) for t in [k/12 for k in range(12)]]
    q=e
d+=' Z'; A=Polygon(O);B=Polygon(P)
print('valid',B.is_valid,'area',A.area,B.area,'max move',A.exterior.hausdorff_distance(B.exterior))
from shapely.geometry import Point
print([(c,round(B.exterior.distance(Point(c)),1)) for c in O if B.exterior.distance(Point(c))>1.8])
if 'w' in sys.argv: open(p,'w').write(s.replace(old,d)); print(d)

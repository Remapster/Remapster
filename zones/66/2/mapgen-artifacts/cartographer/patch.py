s=open('scratch/build.py').read()
s=s.replace("'740,996 744,989","'743,993 744,989")
s=s.replace("for x0,y0,x1,y1,ax,p,q in br:","""from shapely.geometry import Point
from shapely.ops import nearest_points
W=[LineString(w) for w in (south,north,mid,loop,cell)]
for q in ('1173,1068 1177,1066 1186,1064','1195,1108 1190,1111 1182,1112','1302,1003 1306,1001 1314,1000','1302,1045 1306,1047 1314,1048','1046,1067 1047,1062 1048,1055'):
    q=P(q); w=min(W,key=lambda w:w.distance(Point(q[0]))); e=nearest_points(w,Point(q[0]))[0]
    q[0]=(round(e.x),round(e.y)); print(q); add('caves','ledge','walls','rm-s-wall',d(q))
for x0,y0,x1,y1,ax,p,q in br:""",1)
open('scratch/build.py','w').write(s)

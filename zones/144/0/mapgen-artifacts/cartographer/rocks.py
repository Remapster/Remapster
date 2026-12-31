import numpy as np
from shapely.geometry import Polygon
h=np.load('scratch/h.npy')
R=dict(NW=[(1016,900),(1053,888),(1068,930),(1057,945),(1030,943),(1017,924)],NE=[(1255,900),(1312,886),(1318,903),(1339,932),(1305,949),(1267,967),(1254,943)],SW=[(987,1128),(1010,1118),(1049,1123),(1057,1179),(1033,1193),(1009,1199),(998,1165)],SE=[(1243,1141),(1263,1127),(1289,1124),(1303,1163),(1259,1181),(1243,1170),(1249,1160)])
for k,p in R.items():
    P=Polygon(p);o=P.buffer(3).exterior;print(k)
    c=P.centroid
    for t in np.arange(0,1,1/20):
        q=o.interpolate(t,normalized=True);d=np.array([c.x-q.x,c.y-q.y]);d/=np.hypot(*d)
        print((int(q.x),int(q.y)),[round(float(h[int(q.y+d[1]*s),int(q.x+d[0]*s)]),1) for s in (0,4,8,12,18,24)])

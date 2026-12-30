s=open('scratch/ink3.py').read()
s=s.replace("a,b=A0,B0","a,b=A0,B0\nhard=hard+[q for q in soft if q[0]!='wall-443']",1)
s=s.replace("range(850,935)","np.arange(900,911,.5)").replace("range(910,1050)","np.arange(996,1010,.5)").replace("round(float(d),1)","round(float(d),2)").replace("(('place',1792),('region',1664))","(('place',1792),)")
# also report distance per element for the best
s+='''
best=r[0];ref=(0,60,906,1001)
from shapely.geometry import MultiPoint
for q in (best,ref):
    c,sn=math.cos(math.radians(q[1])),math.sin(math.radians(q[1]))
    M=MultiPoint(list(zip(u*c-v*sn+q[2],u*sn+v*c+q[3])))
    print(q,sorted((round(g.distance(M),2),i) for i,g in hard)[:6])
'''
exec(s)

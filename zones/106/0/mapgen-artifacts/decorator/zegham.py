import re,numpy as np
from PIL import Image
import shapely
from shapely.geometry import LineString
from shapely import affinity
im=np.asarray(Image.open('views/map-1160-840-1280-960-x8.png').convert('RGB')).astype(int)
lum=im.sum(2)/3
H,W=lum.shape
ys,xs=np.mgrid[0:H,0:W]; X=1160+(xs+.5)/8; Y=840+(ys+.5)/8
m=(lum>120)&(lum<205)
def pts(i):
    import subprocess
    o=subprocess.run(['./mgpy','svgq.py','path',i],capture_output=True,text=True).stdout
    return [tuple(map(float,a.split(','))) for a in re.findall(r'^\s+\d+\s+([\d.]+,[\d.]+)',o,re.M)]
walls=shapely.union_all([LineString(pts(i)) for i in ['ledge-1','ledge-t25933','ledge-tbb4c1','ledge-tef3e5']])
near=shapely.distance(walls,shapely.points(X,Y))<3.2
from_box=(X>1184)&(X<1268)&(Y>878)&(Y<927)
g=m&from_box&~near
def part(sel):
    return np.c_[X[sel],Y[sel]][::3]
z=part(g&(Y<905)); h=part(g&(Y>=905.5)&(X>1203)&(X<1250))
print('Zegham',z.min(0),z.max(0),'Hill',h.min(0),h.max(0))
res=[]
# m's right edge hidden by the ledge: add a point set for it
m_edge=np.array([[1265.7,897],[1265,893],[1264,889]])
for dx in range(-16,3):
  for dy in range(-10,11):
    a=np.r_[z,m_edge,h]+[dx,dy]
    d=shapely.distance(walls,shapely.points(a)).min()-1.5
    res.append((round(d,2),dx,dy))
for r in sorted(res,reverse=True)[:12]: print(r)
print('--- separately, Zegham mask right of 1189 plus Z corners')
Zc=np.array([[1186,897.2],[1188.5,882],[1187.5,886]])
z=np.r_[z[z[:,0]>1189],Zc,m_edge]
def cl(a,dx,dy): return shapely.distance(walls,shapely.points(a+[dx,dy])).min()-1.5
out=[]
for dx in range(-12,1):
  for dy in range(-2,12):
    zc=cl(z,dx,dy)
    for hx in (0,3,6,9):
      out.append((round(min(zc,cl(h,dx+hx,dy)),2),dx,dy,hx,round(zc,2)))
for hx in (0,3,6,9): print(hx,sorted([o for o in out if o[3]==hx],reverse=True)[:4])

import json,numpy as np
from scipy import ndimage as nd
from shapely.geometry import shape
from shapely.ops import unary_union
from shapely import contains_xy
z=np.load('scratch/m.npz'); r,h,acc,al,t=z['r'],z['h'],z['acc'],z['al'],z['t']
gr=(r<1.7)|(al&(r<0))
plain=nd.binary_fill_holes(acc)
W=nd.binary_closing(gr&plain,iterations=3)|(gr&plain)
free=acc&~t
m=W&plain&~free
m=nd.binary_opening(m,iterations=3)
m[(np.add.outer(np.zeros(2320),np.arange(4000))/4+540>1236)&(np.add.outer(np.zeros(2320),np.arange(4000))/4+540<1392)&(np.add.outer(np.arange(2320),np.zeros(4000))/4+760>1012)&(np.add.outer(np.arange(2320),np.zeros(4000))/4+760<1188)]=0
L,n=nd.label(m)
# walkable
g=json.load(open('walkable.geojson')); 
P=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
X=np.arange(4000)/4+540.125;Y=np.arange(2320)/4+760.125
for k,o in enumerate(nd.find_objects(L)):
    ar=(L[o]==k+1).sum()/16
    if ar<6: continue
    o2=tuple(slice(max(0,q.start-14),q.stop+14) for q in o)
    dil=nd.binary_dilation(L[o2]==k+1,iterations=9)
    A,c=nd.label(dil&free[o2]&W[o2])
    sizes=nd.sum(dil&free[o2]&W[o2],A,range(1,c+1)) if c else []
    c2=sum(s>25 for s in sizes)
    if c2>=2:
        cx,cy=(o[1].start+o[1].stop)/8+540,(o[0].start+o[0].stop)/8+760
        xx,yy=np.meshgrid(X[o[1]],Y[o[0]]); w=contains_xy(P,xx,yy)[L[o]==k+1].mean()
        print(round(cx),round(cy),'area',round(ar),'contacts',c2,'walkable',round(w,2),'h',np.median(h[o][L[o]==k+1]).round(1))

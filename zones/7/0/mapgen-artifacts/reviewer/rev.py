import json,numpy as np
from shapely.geometry import shape
from shapely.ops import unary_union
from shapely import contains_xy
from scipy import ndimage as nd
from PIL import Image
g=json.load(open('walkable.geojson')); P=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
z=np.load('scratch/m.npz');h,al,acc,t,r=z['h'],z['al'],z['acc'],z['t'],z['r']
X=np.arange(4000)/4+540.125;Y=np.arange(2320)/4+760.125
xx,yy=np.meshgrid(X,Y); w=contains_xy(P,xx,yy); np.save('scratch/w.npy',w)
plain=np.ones_like(w); plain[:,(X>835)&(X<1090)]=0; plain[np.ix_((Y>1012)&(Y<1188),(X>1236)&(X<1392))]=0
def lst(m,name,mn):
    L,n=nd.label(m); out=[]
    for k,o in enumerate(nd.find_objects(L)):
        a=(L[o]==k+1).sum()/16
        if a>=mn: out.append((round(a),round((o[1].start+o[1].stop)/8+540),round((o[0].start+o[0].stop)/8+760)))
    print(name,sorted(out,reverse=True)[:45])
lst(nd.binary_opening(acc&~t&~w&plain,iterations=3),'drawn open, data blocked',5)
gr=(r<1.7)&w&plain
lst(nd.binary_opening(gr&~acc,iterations=3)&nd.binary_fill_holes(acc),'walkable ground undrawn inside plains',5)
# split ways: joined in data ground, separate in drawing
fr=acc&~t&plain; F,n=nd.label(fr); s=nd.sum(fr,F,range(1,n+1))/16
print('drawn floor pieces >20:',[(round(s[k-1]),[round(q) for q in (np.array(nd.center_of_mass(F==k))[::-1]/4+[540,760])]) for k in range(1,n+1) if s[k-1]>20])
# narrowest drawn ways: strip of ink 3px -> free width<1.5
z2=np.load('scratch/m.npz')

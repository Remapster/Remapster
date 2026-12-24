import numpy as np,json
from scipy import ndimage as nd
from shapely.geometry import LineString
z=np.load('scratch/h.npz');op,nm=z['op'],z['nm'];fm=np.load('scratch/fm.npy');U0,V0=400,280
s2=nd.gaussian_filter(np.where(nm,0,op),4);gy,gx=np.gradient(s2);gy*=1.6;gx*=1.6;q=np.hypot(gx,gy)
sel=(q>.2)&(-gy>.5*q)&nd.binary_erosion(fm,iterations=7)
sel=nd.binary_opening(sel,iterations=2);lab,n=nd.label(sel);out=[]
for i,o in enumerate(nd.find_objects(lab),1):
    k=lab[o]==i;hh=op[o][k];w=(o[1].stop-o[1].start)/2
    r=np.percentile(hh,97)-np.percentile(hh,3)
    if w<18 or r<5.5 or r>10 or np.percentile(q[o][k],90)>.5:continue
    xs=np.arange(k.shape[1]);t=nd.gaussian_filter1d(k.argmax(0).astype(float),8,mode='nearest')
    P=[(x/2+U0+o[1].start/2,y/2+V0+o[0].start/2) for x,y in zip(xs,t)]
    c=len(P)//7;P=P[c:len(P)-c]
    if len(P)<44:continue
    L=[[round(a),round(b)] for a,b in LineString(P).simplify(1.3).coords];out.append(L);print(round(r,1),L)
json.dump(out,open('scratch/slopes.json','w'))

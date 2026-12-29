import numpy as np, contourpy
from scipy import ndimage as N
from shapely.geometry import LineString,Point
H=np.load('scratch/H.npy');G=np.where(np.isfinite(H),H,90.)
S=N.median_filter(G,5)
S=N.gaussian_filter(S,1.2)
gy,gx=np.gradient(S); sl=np.hypot(gx,gy)*4*0.8  # yalm per yalm
for L in (7.5,23,39,55):
  for c in contourpy.contour_generator(z=S).lines(L):
    if len(c)<200: continue
    s=sl[c[:,1].astype(int),c[:,0].astype(int)]
    m=N.uniform_filter1d(s,17,mode='nearest')
    p=c/4+[500,480]
    lab,n=N.label(m<1.3)
    out=[]
    for i in range(1,n+1):
      k=np.where(lab==i)[0]
      if len(k)>14: q=p[k]; out.append((tuple(q[0].round().astype(int).tolist()),tuple(q[-1].round().astype(int).tolist()),round(float(m[k].min()),2)))
    ln=LineString(p); 
    if ln.length>100: print(L,'len',round(ln.length),[round(v) for v in ln.bounds],out)

from PIL import Image;import numpy as np,json
from scipy import ndimage as N
im=np.array(Image.open("heightmap.L0.webp").convert("RGBA")).astype(float)
s=json.load(open("heightmap.L0.json"))['height'];h=s['min']+im[...,0]/255*(s['max']-s['min']);a=im[...,3]>0
# mid-height ground (0..1.3 yalm) with a gentle slope: ramps
g=N.gaussian_filter(h,0.7);gy,gx=np.gradient(g);d=np.degrees(np.arctan(np.hypot(gx,gy)*3.2))
ok=a&(h>-.4)&(h<1.5)&(d<42);ok[:, :1230]=0
l,c=N.label(ok)
for z,o in enumerate(N.find_objects(l),1):
  m=l==z if False else (l[o]==z)
  if m.sum()<25: continue
  b=[max(0,o[0].start-3),o[0].stop+3,o[1].start-3,o[1].stop+3];H=h[b[0]:b[1],b[2]:b[3]];M=np.zeros(H.shape,bool);M[o[0].start-b[0]:o[0].stop-b[0],o[1].start-b[2]:o[1].stop-b[2]]=m
  r=N.binary_dilation(M,iterations=2)
  print([o[1].start/2,o[0].start/2,o[1].stop/2,o[0].stop/2],"cells",m.sum(),"h in",round(h[o][m].min(),1),round(h[o][m].max(),1),"round",round(H[r].min(),1),round(H[r].max(),1))

from PIL import Image;import numpy as np,json
from collections import deque
im=np.array(Image.open("heightmap.L0.webp").convert("RGBA")).astype(float);print(im.shape)
s=json.load(open("heightmap.L0.json"))['height'];h=s['min']+im[...,0]/255*(s['max']-s['min']);a=im[...,3]>0
print("grey step",(s['max']-s['min'])/255, "channels differ",(im[...,0]!=im[...,1]).any())
R={"J1":[(1301,872.5),(1307.5,867)],"J2":[(1237,936.5),(1243.5,931)],"K":[(1385.5,939.5),(1379,933.5)],"E":[(664.5,1234.5),(670,1240.5)]}
for k,(t,f) in R.items():
  p=[]
  for u in np.linspace(-.5,1.3,19):
    x=t[0]+(f[0]-t[0])*u;y=t[1]+(f[1]-t[1])*u;i,j=int(y*2),int(x*2);p.append(round(h[i,j],1) if a[i,j] else None)
  print(k,p)
# steep limit per cell (0.3125 yalm): flood from the mud and list where it gets over 2 yalm
for deg in (35,42,50):
  lim=np.tan(np.radians(deg))*.3125+.1
  seen=np.zeros(a.shape,bool);q=deque([(1720,2620)]);seen[1720,2620]=1;src={}
  first=[]
  up=np.zeros(a.shape,bool)
  while q:
    i,j=q.popleft()
    if h[i,j]>1.5: 
      up[i,j]=1;continue
    for di,dj in((0,1),(1,0),(0,-1),(-1,0)):
      m,n=i+di,j+dj
      if a[m,n] and not seen[m,n] and abs(h[m,n]-h[i,j])<=lim and n>1230: seen[m,n]=1;q.append((m,n))
  from scipy import ndimage as N
  l,c=N.label(up,np.ones((3,3)));print(deg,seen.sum(),c)
  for z,o in enumerate(N.find_objects(l),1):
    ct=(l==z).sum()
    if ct>=2: print("   ",[o[1].start/2,o[0].start/2,o[1].stop/2,o[0].stop/2],ct)

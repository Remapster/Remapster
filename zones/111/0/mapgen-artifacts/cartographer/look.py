import sys; sys.path.insert(0,'scratch')
from build import *
from PIL import ImageDraw
S=2
img=np.clip((grad/3),0,1)*200
im=Image.fromarray(np.uint8(255-img)[::2,::2]).convert('RGB'); d=ImageDraw.Draw(im)
f=lambda p:[((x-X0)*S,(y-Y0)*S) for x,y in p]
for g in W:
  for r in [g.exterior,*g.interiors]: d.line(f(r.coords),fill=(0,170,60))
for lev in range(-9,120,20):
  for l in lines_at(hs,lev+0.):
    if len(l)>40:
      gg=grad[np.clip(((l[:,1]-Y0)*4).astype(int),0,h.shape[0]-1),np.clip(((l[:,0]-X0)*4).astype(int),0,h.shape[1]-1)]
      p=f(l)
      for i in range(0,len(p)-1): d.line(p[i:i+2],fill=(230,0,0) if gg[i]>1.2 else (0,80,255),width=2)
im.save(R/'scratch/look.png'); print(im.size)

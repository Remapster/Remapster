from PIL import Image
import numpy as np
c=Image.new('RGB',(2120,2120))
for i in range(9): c.paste(Image.open(f'views/b{i+1}.png').convert('RGB').resize((700,700)),((i%3)*710,(i//3)*710))
c.save('scratch/m4.png')
from collections import deque
for r in (0,1):
  for q in (0,1):
    a=np.asarray(Image.open(f'texturemap.floor.{r}_{q}.webp').convert('RGB')).astype(int)
    m=(a[...,0]-a[...,2]>50)&(a[...,0]<235)
    pts={(int(x),int(y)) for y,x in zip(*np.nonzero(m))}
    while pts:
        s=[pts.pop()];g=[]
        while s:
            x,y=s.pop();g.append((x,y))
            for dx in range(-3,4):
                for dy in range(-3,4):
                    if (x+dx,y+dy) in pts: pts.remove((x+dx,y+dy)); s.append((x+dx,y+dy))
        if len(g)>8: print('fire',(sum(p[0] for p in g)/len(g)+q*2048)/2,(sum(p[1] for p in g)/len(g)+r*2048)/2,len(g))

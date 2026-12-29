import numpy as np,sys
from PIL import Image,ImageDraw
z=np.load('scratch/m.npz'); r,t,acc,al=z['r'],z['t'],z['acc'],z['al']
v=np.clip(r,0,14)/14
c=np.stack([60+195*v,90+130*v,200-150*v],-1); c[(r>=1)&(r<1.7)]=[90,200,200]
c[~al]=[255,255,255]
c[~acc]*=.62
c[t]=[255,0,0]
im=Image.fromarray(c.astype(np.uint8))
for n,b in {'W1':(560,780,780,1010),'W2':(600,990,850,1260),'E1':(1180,920,1420,1060),'E2':(1370,930,1520,1200),'E3':(1180,1160,1500,1325),'E4':(1170,1020,1260,1200)}.items():
    q=im.crop([(b[0]-540)*4,(b[1]-760)*4,(b[2]-540)*4,(b[3]-760)*4]); f=min(1600/q.width,1600/q.height,2); q=q.resize((int(q.width*f),int(q.height*f)))
    d=ImageDraw.Draw(q)
    for x in range(b[0]//20*20+20,b[2],20): d.text(((x-b[0])*4*f,1),str(x),fill='yellow')
    for y in range(b[1]//20*20+20,b[3],20): d.text((1,(y-b[1])*4*f),str(y),fill='yellow')
    q.save(f'scratch/ov-{n}.png')

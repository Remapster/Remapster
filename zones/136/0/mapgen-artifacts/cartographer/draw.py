# overlay arcs with ruler on height gradient image: draw.py x0 y0 x1 y1 zoom out
import sys,pickle,numpy as np
from PIL import Image,ImageDraw
x0,y0,x1,y1,z=map(int,sys.argv[1:6]);out=sys.argv[6]
S,P,arcs=pickle.load(open('scratch/arcs.pkl','rb'))
g=np.load('scratch/g.npy')
w=g[(y0-668)*2:(y1-668)*2,(x0-636)*2:(x1-636)*2]
w=np.nan_to_num(w,nan=-11)
# shade: 5-yalm bands
im=np.stack([(w%20)/20*200+40,(w+11)/135*220+30,255-(w+11)/135*220],-1).clip(0,255).astype('uint8')
im=Image.fromarray(im).resize(((x1-x0)*z,(y1-y0)*z),0);d=ImageDraw.Draw(im)
for t in range((x0//10+1)*10,x1,10): d.line([((t-x0)*z,0),((t-x0)*z,6 if t%50 else 14)],fill='white');(t%20==0) and d.text(((t-x0)*z+2,6),str(t),fill='white')
for t in range((y0//10+1)*10,y1,10): d.line([(0,(t-y0)*z),(6,(t-y0)*z)],fill='white');(t%20==0) and d.text((8,(t-y0)*z-5),str(t),fill='white')
for n,(a,b,l) in enumerate(arcs):
    c=[((x-x0)*z,(y-y0)*z) for x,y in l.coords];d.line(c,fill=(255,0,0),width=2)
    for q in c: d.ellipse([q[0]-2,q[1]-2,q[0]+2,q[1]+2],fill='black')
im.save(out)

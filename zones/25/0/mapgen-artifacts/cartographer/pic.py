import numpy as np,re,sys
from PIL import Image,ImageDraw
d=np.load('scratch/h.npz');g=d['g'];ok=d['ok'];H=d['H']
x0,y0,x1,y1=map(int,sys.argv[1:5]);z=int(sys.argv[5])
v=255-np.clip(g/1.2,0,1)*255
im=np.stack([v,v,v],-1).astype(np.uint8); im[~ok]=(150,190,230)
gm=np.array(Image.open('gamemap.webp').convert('RGB').resize((2048,2048),Image.BICUBIC)); gm=np.roll(gm,(-1,-2),(0,1))
def fin(a,name):
    p=Image.fromarray(a[y0:y1,x0:x1]).resize(((x1-x0)*z,(y1-y0)*z),Image.BICUBIC);D=ImageDraw.Draw(p)
    t=open('walls.svg').read()
    for m in re.finditer(r' d="([^"]+)"',t):
        for sp in m[1].split('M')[1:]:
            q=[((float(a)-x0)*z,(float(b)-y0)*z) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sp)]
            if len(q)>1:D.line(q,fill=(220,0,180),width=2)
    for i in range((x0//50+1)*50,x1,50):
        D.line([((i-x0)*z,0),((i-x0)*z,(y1-y0)*z)],fill=(90,140,220),width=1);D.text(((i-x0)*z+2,2),str(i),fill=(0,0,200))
    for i in range((y0//50+1)*50,y1,50):
        D.line([(0,(i-y0)*z),((x1-x0)*z,(i-y0)*z)],fill=(90,140,220),width=1);D.text((2,(i-y0)*z+1),str(i),fill=(0,0,200))
    try:
        for e in (open('scratch/ov.txt') if len(sys.argv)>7 else []):
            q=[tuple((float(c)-o)*z for c,o in zip(s.split(','),(x0,y0))) for s in e.split()]
            D.line(q,fill=(230,40,0),width=2)
    except FileNotFoundError:pass
    p.save('scratch/%s-%s.png'%(sys.argv[6],name))
c=(gm.astype(float)-128)*2.2+100
fin(np.clip(c,0,255).astype(np.uint8),'gm'); fin(im,'slope')

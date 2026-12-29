import json,glob,re,sys; sys.path.insert(0,'scratch')
import numpy as np, pickle
from PIL import Image, ImageDraw
j=json.load(open('texturemap.full.json')); g=j.get('grid') or j['size'][0]; ts=j['tiles'] if isinstance(j.get('tiles'),int) else None
fs=glob.glob('texturemap.full.*_*.webp'); t=Image.open(fs[0]).size[0]; print(g,t,j.get('tiles') if not isinstance(j.get('tiles'),list) else len(j['tiles']))
def mosaic(kind,out=4096):
    k=out/ g; im=Image.new('RGB',(out,out),(30,30,40))
    for f in glob.glob(f'texturemap.{kind}.*_*.webp'):
        y,x=map(int,re.search(r'\.(\d+)_(\d+)\.webp',f).groups()); s=round(t*k)
        a=Image.open(f).convert('RGBA').resize((s,s),Image.BOX); im.paste(a,(round(x*t*k),round(y*t*k)),a)
    return im
F=mosaic('full'); F.save('scratch/full.png'); mosaic('L0').save('scratch/l0.png')
R,P=pickle.load(open('scratch/routes.pkl','rb'))
def crop(im,n,a,b,c,d,k=2):
    a0=np.asarray(im.crop((a*2,b*2,c*2,d*2))).astype(float); a0=np.clip(a0*1.9+15,0,255).astype(np.uint8)
    q=Image.fromarray(a0); dr=ImageDraw.Draw(q)
    for x in range(a//50*50+50,c,50): dr.line([((x-a)*2,0),((x-a)*2,9999)],fill=(90,90,160)); dr.text(((x-a)*2+1,1),str(x),fill=(0,255,255))
    for y in range(b//50*50+50,d,50): dr.line([(0,(y-b)*2),(9999,(y-b)*2)],fill=(90,90,160)); dr.text((1,(y-b)*2),str(y),fill=(0,255,255))
    q.save(f'scratch/{n}.png')
crop(F,'f_NW',320,500,1040,1220); crop(F,'f_NE',960,680,1680,1260); crop(F,'f_SW',400,1100,1020,1820); crop(F,'f_SE',860,1060,1440,1680)
s=np.load('scratch/s.npy'); ok=np.load('scratch/base.npz')['ok']; b=((s>.8)&ok)[::2,::2]
f=np.asarray(F).copy(); f=np.clip(f.astype(int)*2+15,0,255).astype(np.uint8); y,x=np.nonzero(b); f[y+480*2,x+320*2]=(255,40,40); F2=Image.fromarray(f)
def crop2(n,a,b,c,d):
    q=F2.crop((a*2,b*2,c*2,d*2)); dr=ImageDraw.Draw(q)
    for x in range(a//50*50+50,c,50): dr.text(((x-a)*2+1,1),str(x),fill=(0,255,255)); dr.line([((x-a)*2,0),((x-a)*2,9999)],fill=(90,90,200))
    for y in range(b//50*50+50,d,50): dr.text((1,(y-b)*2),str(y),fill=(0,255,255)); dr.line([(0,(y-b)*2),(9999,(y-b)*2)],fill=(90,90,200))
    q.save(f'scratch/{n}.png')
crop2('f_NW',320,500,1040,1220); crop2('f_NE',960,680,1680,1260); crop2('f_SW',400,1100,1020,1820); crop2('f_SE',860,1060,1440,1680)

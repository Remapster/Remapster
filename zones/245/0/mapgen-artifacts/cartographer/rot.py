# strips along the street: t across (right=SE), q along (down=SW); O=(1200,700)
import sys,json,os
sys.path.insert(0,os.getcwd())
import numpy as np
from PIL import Image,ImageDraw
import measure
O=(1200.,700.);C=3**.5/2
def P(t,q): return (O[0]+t*C-q*.5, O[1]+t*.5+q*C)
def draw_poly(d,ring,t0,q0,z,col):
    pts=[]
    for x,y in ring:
        dx,dy=x-O[0],y-O[1]; pts.append(((dx*C+dy*.5-t0)*z,(-dx*.5+dy*C-q0)*z))
    d.line(pts+pts[:1],fill=col,width=2)
if __name__=='__main__':
    t0,q0,t1,q1,z=map(int,sys.argv[1:6]);out=sys.argv[6]
    H,W=(q1-q0)*z,(t1-t0)*z
    jj,ii=np.meshgrid(np.arange(W),np.arange(H))
    T=t0+(jj+.5)/z;Q=q0+(ii+.5)/z
    X=(O[0]+T*C-Q*.5);Y=(O[1]+T*.5+Q*C)
    xi=np.clip(X.astype(int),0,2047);yi=np.clip(Y.astype(int),0,2047)
    tiles=[]
    ks=np.array([[40,20,60],[60,90,230],[30,200,200],[120,230,90],[250,220,50],[240,100,20],[120,0,0]],float)
    def turbo(x):
        x=x*6;return np.stack([np.interp(x,range(7),ks[:,i]) for i in range(3)],-1)/255
    for l in('street','lower'):
        js=json.load(open(f'heightmap.{l}.json'));a=np.asarray(Image.open(f'heightmap.{l}.webp'))
        h=measure.heights(l,0,0,2048,2048)
        h=h[0] if isinstance(h,tuple) else h
        h=np.asarray(h,float)
        s=h.shape[0]/2048
        v=h[np.clip((Y*s).astype(int),0,h.shape[0]-1),np.clip((X*s).astype(int),0,h.shape[1]-1)]
        c=(turbo(np.clip((np.nan_to_num(v)+7)/21,0,1))[...,:3]*255).astype(np.uint8);c[np.isnan(v)]=150
        tiles.append(Image.fromarray(c))
    gm=np.asarray(Image.open('gamemap.webp').convert('RGB').resize((2048,2048)))
    tiles.append(Image.fromarray(gm[np.clip(yi+2,0,2047),np.clip(xi+11,0,2047)]))
    for l in('street','lower'):
        big=Image.new('RGB',(2048,2048),'white')
        js=json.load(open(f'texturemap.{l}.json'))
        n=js.get('tiles')
        for f in os.listdir('.'):
            if f.startswith(f'texturemap.{l}.') and f.endswith('webp'):
                c,r=map(int,f.split('.')[2].split('_'))
                big.paste(Image.open(f).convert('RGB').resize((512,512)),(r*512,c*512))
        tiles.append(Image.fromarray(np.asarray(big)[yi,xi]))
    wk=json.load(open('walkable.geojson'))['features']
    rm=json.load(open('rooms.geojson'))['features']
    for k in (0,1,2,3,4):
        d=ImageDraw.Draw(tiles[k])
        for f in wk:
            g=f['geometry'];pp=f['properties']
            for poly in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
                for r in poly: draw_poly(d,r,t0,q0,z,(0,160,0) if pp['level']==0 else (255,0,255))
        for q in range((q0//20)*20,q1,20):
            d.line([(0,(q-q0)*z),(6 if q%100 else W,(q-q0)*z)],fill=(120,120,255));d.text((8,(q-q0)*z-5),str(q),fill=(0,0,0) if k!=0 else (255,255,255))
        for t in range((t0//20)*20,t1,20):
            d.line([((t-t0)*z,0),((t-t0)*z,8 if t%40 else H)],fill=(170,170,255));d.text(((t-t0)*z+2,8),str(t),fill=(0,0,0) if k!=0 else (255,255,255))
    S=Image.new('RGB',(W*5+40,H),'white')
    for k,t in enumerate(tiles): S.paste(t,(k*(W+10),0))
    S.save(out)

# rock floor and lava of a trim on a 4096 grid (2 per map px), and the cave with its lava filled in
import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
def load(l):
    rock=np.zeros((4096,4096),bool); lava=rock.copy()
    for t in json.load(open(f'texturemap.{l}.json'))['tiles']:
        a=np.asarray(Image.open(t['file']).convert('RGB')).astype(int)
        r,g,b=a[...,0],a[...,1],a[...,2]
        o=(r>220)&(g>100)&(g<190)&(b<90); e=(r>240)&(g>238)&(b>225)
        n=t['w']//4
        def d(m): return m.reshape(n,4,n,4).mean((1,3))
        ys,xs=t['y']//4,t['x']//4
        O=d(o)>.5; E=d(e)>.5
        lava[ys:ys+n,xs:xs+n]=O; rock[ys:ys+n,xs:xs+n]=~O&~E
    return rock,lava
def cave(rock,close=3):
    c=nd.binary_closing(rock,iterations=close)
    lab,_=nd.label(~c); return lab!=lab[0,0]
if __name__=='__main__':
    for l in('halls','lower'):
        r,o=load(l); c=cave(r); np.savez_compressed(f'scratch/{l}.npz',rock=r,lava=o,cave=c)
        print(l,r.sum(),o.sum(),c.sum(),nd.label(c)[1])
        Image.fromarray(np.where(r,90,np.where(c&o,170,np.where(c,210,255))).astype('uint8')[600:3700,300:3800]).resize((1750,1550)).save(f'scratch/{l}.png')

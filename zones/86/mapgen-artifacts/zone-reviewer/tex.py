import json
from PIL import Image,ImageDraw
R='./'
D=json.load(open(R+'passages.json'))
import re
def b(g):
    xs=[];ys=[]
    def w(c):
        if isinstance(c[0],(int,float)): xs.append(c[0]);ys.append(c[1])
        else: [w(k) for k in c]
    for f in g['features']: w(f['geometry']['coordinates'])
    return min(xs),min(ys),max(xs),max(ys)
for i in range(1,19):
    x0,y0,x1,y1=b(json.load(open(R+f'maps/{i}/walkable.geojson')))
    bx=[int(x0-64-20),int(y0-64-20),int(x1-64+20),int(y1-64+20)]
    v=R+f'maps/{i}/views/'
    import glob; ims=[Image.open(sorted(glob.glob(v+n+'*-64-64-1984-1984-x1.png'))[0]).convert('RGB').crop(bx) for n in ('texture','height')]
    s=min(980/ims[0].width,1300/ims[0].height,4)
    z=(int(ims[0].width*s),int(ims[0].height*s))
    o=Image.new('RGB',(z[0]*2+10,z[1]))
    for k,a in enumerate(ims):
        a=a.resize(z,3);d=ImageDraw.Draw(a)
        for t in range(0,2048,32):
            X=(t-64-bx[0])*s;Y=(t-64-bx[1])*s
            if 0<X<z[0]: d.text((X,0),str(t),fill=(200,0,0)); d.line([X,0,X,8],fill=(200,0,0))
            if 0<Y<z[1]: d.text((0,Y),str(t),fill=(200,0,0))
        o.paste(a,(k*(z[0]+10),0))
    o.save(R+f'scratch/t{i}.png')

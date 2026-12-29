import json,os
from PIL import Image,ImageDraw
R='./'
P=json.load(open(R+'passages.json'))['passages']
def b(g):
    xs=[];ys=[]
    def w(c):
        if isinstance(c[0],(int,float)): xs.append(c[0]);ys.append(c[1])
        else: [w(k) for k in c]
    for f in g['features']: w(f['geometry']['coordinates'])
    return min(xs),min(ys),max(xs),max(ys)
for i in range(1,19):
    g=json.load(open(R+f'maps/{i}/walkable.geojson')); x0,y0,x1,y1=b(g)
    v=R+f'maps/{i}/views/'
    m=[f for f in os.listdir(v) if f.startswith('map-')]
    a=Image.open(v+'map-64-64-1984-1984-x1.png').convert('RGB'); c=Image.open(v+'gamemap-64-64-1984-1984-x1.png').convert('RGB')
    bx=[int(max(0,x0-64-50)),int(max(0,y0-64-50)),int(min(1920,x1-64+50)),int(min(1920,y1-64+50))]
    a=a.crop(bx);c=c.crop(bx)
    s=min(2,980/a.width); s=min(s,1500/a.height)
    d=ImageDraw.Draw(a)
    for p in P:
        for k,q in p['px'].items():
            if int(k)==i:
                o=[n for n in p['maps'] if n!=i][0]
                d.text((q[0]-64-bx[0]+8,q[1]-64-bx[1]-5),str(o),fill=(200,0,0))
                d.ellipse([q[0]-64-bx[0]-3,q[1]-64-bx[1]-3,q[0]-64-bx[0]+3,q[1]-64-bx[1]+3],outline=(200,0,0))
    z=(int(a.width*s),int(a.height*s)); a=a.resize(z,3);c=c.resize(z,3)
    o=Image.new('RGB',(z[0]*2+10,z[1]));o.paste(a,(0,0));o.paste(c,(z[0]+10,0));o.save(R+f'scratch/p{i}.png'); print(i,[round(t) for t in (x0,y0,x1,y1)],bx,z)

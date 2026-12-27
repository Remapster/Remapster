import json,re,numpy as np
from PIL import Image,ImageDraw,ImageFilter
S=2
def blank(): return Image.new('L',(2048*S,2048*S),0)
data=blank();d=ImageDraw.Draw(data)
for f in json.load(open('walkable.geojson'))['features']:
    if f['geometry']['type']!='Polygon': print('multi');continue
    r=f['geometry']['coordinates']
    d.polygon([(x*S,y*S) for x,y in r[0]],fill=255)
    for h in r[1:]: d.polygon([(x*S,y*S) for x,y in h],fill=0)
acc=np.zeros((2048*S,2048*S),bool)
for l in open('drawing.svg'):
    if 'id="floor-' in l:
        p=re.search(r' d="([^"]+)"',l).group(1)
        for sub in p.split('M')[1:]:
            v=[float(n) for n in re.findall(r'-?[\d.]+',sub)]
            im=blank();ImageDraw.Draw(im).polygon([(v[i]*S,v[i+1]*S) for i in range(0,len(v)-1,2)],fill=1)
            acc^=np.array(im,bool)
D=np.array(data)>0
print('bounds data',np.argwhere(D).min(0)/S,np.argwhere(D).max(0)/S)
def rep(name,m,n):
    im=Image.fromarray((m*255).astype('uint8'))
    k=n*S*2+1
    er=np.array(im.filter(ImageFilter.MinFilter(k)))>0
    seen=[];pts=np.argwhere(er)
    for y,x in pts:
        if all((y-a)**2+(x-b)**2>(24*S)**2 for a,b in seen): seen.append((y,x))
    print(name,'deeper than',2*n,'px at',[(round(x/S),round(y/S)) for y,x in seen])
for n in (2,3,4): rep('data floor not drawn',D&~acc,n);rep('drawn, no data floor',acc&~D,n)

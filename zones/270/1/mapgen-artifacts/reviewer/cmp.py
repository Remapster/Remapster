import re,numpy as np
from PIL import Image,ImageDraw
import xml.etree.ElementTree as ET
from scipy import ndimage as N
def mask(ids=None):
    m=np.zeros((2048,2048),bool)
    for e in ET.parse('drawing.svg').iter():
        if e.tag.endswith('path') and e.get('id','').startswith('floor'):
            for s in e.get('d').split('M')[1:]:
                p=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)]
                im=Image.new('1',(2048,2048));ImageDraw.Draw(im).polygon(p,fill=1);
                if e.get('id')=='floor-1': m^=np.array(im)
                else: m|=np.array(im)
    return m
d=mask()
import glob
print(Image.open('walkable.floor-L0.png').size,Image.open('walkable.floor-L0.png').mode)
w=np.array(Image.open('walkable.floor-L0.png').convert('RGBA').resize((2048,2048),0))
print(np.unique(w.reshape(-1,4),axis=0)[:6])
t=Image.open('views/texture.caves-64-64-1984-1984-x1.png').convert('L'); a=np.full((2048,2048),255,np.uint8); a[64:1984,64:1984]=np.array(t); tx=a<150
for n,x in(('drawn, no texture',d&~tx),('texture, not drawn',tx&~d)):
    o=N.binary_opening(x,np.ones((6,6)));l,k=N.label(o)
    print(n,x.sum())
    for i,s in enumerate(N.find_objects(l)): 
        c=(l[s]==i+1).sum()
        if c>80: print(c,[s[1].start,s[0].start,s[1].stop,s[0].stop])

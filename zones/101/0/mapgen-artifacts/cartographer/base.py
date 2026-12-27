import json,re
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as N
from shapely.geometry import Polygon
g=json.load(open('walkable.geojson'))
S=2
im=Image.new('1',(2048*S,2048*S));d=ImageDraw.Draw(im)
f=g['features'][0]
r=f['geometry']['coordinates']
d.polygon([(x*S,y*S) for x,y in r[0]],fill=1)
for h in r[1:]:d.polygon([(x*S,y*S) for x,y in h],fill=0)
m=np.array(im)
np.save('scratch/m.npy',m)
disk=lambda k:(lambda a:(a[0]**2+a[1]**2<=k*k))(np.mgrid[-k:k+1,-k:k+1])
o=N.binary_opening(m,disk(5))   # 2.5px
l,n=N.label(o)
k=l[1100*S,1000*S]; print(n,k)
o=l==k
print(o.sum()[path])
np.save('scratch/o.npy',o)
Image.fromarray((o*255).astype('uint8')).crop((620*S,430*S,1520*S,1590*S)).save('scratch/o.png')

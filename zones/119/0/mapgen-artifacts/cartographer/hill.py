# round hillocks: closed contours 5 yalm under a top, 1 in 4 steep or more
import json,numpy as np
from PIL import Image
from scipy import ndimage as N
from shapely.geometry import shape
im=np.array(Image.open('heightmap.land.webp').convert('RGB'))[::4,::4,0].astype(float)*112.7/255-47.95
from PIL import ImageDraw
g=json.load(open('walkable.geojson')); m=Image.new('L',(2048,2048)); d=ImageDraw.Draw(m)
p=shape(g['features'][0]['geometry']); d.polygon(list(p.exterior.coords),fill=1)
for r in p.interiors: d.polygon(list(r.coords),fill=0)
M=np.array(m)>0
h=np.where(M,im,-99.); hs=N.gaussian_filter(im,1.5)
top=(N.maximum_filter(np.where(M,hs,-99),25)==hs)&M
edge=N.binary_dilation(~M,iterations=2)
for y,x in np.argwhere(top):
    l,_=N.label((hs>hs[y,x]-5)&(im>-90)); q=l==l[y,x]; a=q.sum()
    if a<5000 and not (q&edge).any(): 
        r=(a/np.pi)**.5; print((x,y),'h%.1f'%hs[y,x],'area px',a,'slope %.2f'%(5/(r*1.25)))

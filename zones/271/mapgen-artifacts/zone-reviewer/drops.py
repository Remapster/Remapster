import json,glob,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
R='.'
for m in range(1,19):
    j=glob.glob(R+f'/maps/{m}/heightmap.*.json')[0]; J=json.load(open(j))
    a=np.array(Image.open(j.replace('.json','.webp'))).astype(float)
    # 16 bit in R,G assumed
    v=a[...,0]*256+a[...,1]; lo,hi=J['height']['min'],J['height']['max']
    h=lo+v/65535*(hi-lo); ok=a[...,3]>0; h[~ok]=np.nan
    fl=Image.new('L',(4096,4096)); d=ImageDraw.Draw(fl)
    g=json.load(open(R+f'/maps/{m}/walkable.geojson'))
    for f in g['features']:
        G=f['geometry']; ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for p in ps:
            d.polygon([(x*2,y*2) for x,y,*_ in p[0]],fill=1)
            for q in p[1:]: d.polygon([(x*2,y*2) for x,y,*_ in q],fill=0)
    w=N.binary_erosion(np.array(fl)>0,iterations=9)
    mx=N.maximum_filter(np.nan_to_num(h,nan=-999),5); mn=N.minimum_filter(np.nan_to_num(h,nan=999),5)
    s=(mx-mn>1.2)&w&(mx>-900)&(mn<900)
    L,n=N.label(N.binary_dilation(s,iterations=4))
    out=[]
    for i,sl in enumerate(N.find_objects(L),1):
        c=(L[sl]==i)&s[sl]
        if c.sum()>40: out.append((int(c.sum()),[sl[1].start//2,sl[0].start//2,sl[1].stop//2,sl[0].stop//2],round(float((mx-mn)[sl][c].max()),1)))
    print(m,'range',round(float(np.nanmin(h)),1),round(float(np.nanmax(h)),1),'walk med',round(float(np.nanmedian(h[w])),1),sorted(out,reverse=True)[:8])

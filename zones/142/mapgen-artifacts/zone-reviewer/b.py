import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
for m,k,s in ((1,2,1.6),(2,1,3.2)):
    im=np.array(Image.open(f'maps/{m}/heightmap.cave.webp')).astype(float)
    if m==1: print(im[1880:1884,2400:2402])
    j=json.load(open(f'maps/{m}/heightmap.cave.json'));st=j['range']['yalm_per_step'];lo=j['height']['min']
    H=lo+im[...,0]*st; al=im[...,3]
    g=json.load(open(f'maps/{m}/walkable.geojson'))['features'][0]['geometry']
    for p in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        for r in p[1:]:
            a=np.array(r)[:,:2];A=abs(np.sum(a[:-1,0]*a[1:,1]-a[1:,0]*a[:-1,1]))/2/s/s
            if A<9: continue
            (x0,y0),(x1,y1)=a.min(0),a.max(0)
            h=H[int(y0*k):int(y1*k)+1,int(x0*k):int(x1*k)+1];q=al[int(y0*k):int(y1*k)+1,int(x0*k):int(x1*k)+1]>0
            if q.sum(): print(m,(round(x0),round(y0),round(x1),round(y1)),'sq yalm',round(A),'rise',round(h[q].max()-np.percentile(h[q],10),1),'empty',round(1-q.mean(),2))

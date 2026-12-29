import json,glob,re
from PIL import Image
import numpy as np
from scipy import ndimage as nd
def area(r):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
for i in range(1,19):
    g=json.load(open(f'maps/{i}/walkable.geojson'))
    out=[]
    for f in g['features']:
        G=f['geometry'];P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for p in P:
            for r in p[1:]:
                a=area(r)/2.56
                if 4<a<120: out.append((round(a),round(sum(q[0] for q in r)/len(r)),round(sum(q[1] for q in r)/len(r))))
    print(i,'holes yalm2,x,y:',sorted(out,reverse=True))
    svg=open(f'maps/{i}/drawing.svg').read()
    small=[]
    pts=[]
    for m in re.finditer(r'<path id="([^"]+)" [^>]*data-layer="walls"[^>]* d="([^"]+)"',svg):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[2])];q=list(zip(n[::2],n[1::2]))
        if 'Z' in m[2] and area(q)<300 and 'data-pit' not in m[0]: small.append((m[1],round(area(q)/2.56),q[0]))
        for a,b in zip(q,q[1:]+([q[0]] if 'Z' in m[2] else [])):
            k=int(max(abs(a[0]-b[0]),abs(a[1]-b[1])))+1
            pts+= [(a[0]+(b[0]-a[0])*t/k,a[1]+(b[1]-a[1])*t/k) for t in range(k+1)]
    print('   drawn small closed:',small)
    l=glob.glob(f'maps/{i}/heightmap.*.json')[0];m=json.load(open(l))
    a=np.array(Image.open(l.replace('.json','.webp'))).astype(float)
    ok=a[...,3]>0 if a.shape[2]==4 else np.ones(a.shape[:2],bool)
    h=m['height']['min']+(m['height']['max']-m['height']['min'])*(a[...,0]*256+a[...,1])/65535
    h=h[::2,::2];ok=ok[::2,::2]
    from PIL import ImageDraw
    fl=Image.new('L',(2048,2048));d=ImageDraw.Draw(fl)
    for f in g['features']:
        G=f['geometry'];P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for p in P: d.polygon([tuple(q) for q in p[0]],fill=1)
    fl=nd.binary_erosion(np.array(fl)>0,iterations=4)
    st=(nd.maximum_filter(h,3)-nd.minimum_filter(h,3))>1.6
    dr=np.zeros((2048,2048),bool)
    for x,y in pts: dr[min(2047,int(y)),min(2047,int(x))]=1
    st&=fl&~nd.binary_dilation(dr,iterations=6)
    L,n=nd.label(st,np.ones((3,3)))
    o=[]
    for k,s in enumerate(nd.find_objects(L),1):
        c=(L==k)[s] if 0 else (L[s]==k)
        if c.sum()>=14: o.append((int(c.sum()),s[1].start,s[0].start,s[1].stop,s[0].stop))
    print('   steep, undrawn:',sorted(o,reverse=True)[:12])

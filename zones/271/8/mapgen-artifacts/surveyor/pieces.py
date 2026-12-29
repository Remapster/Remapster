import json,subprocess,re
from pathlib import Path
d=json.load(open('walkable.geojson'))
from PIL import Image,ImageDraw
pts=[];info=[]
def inside(rings,S=16):
    xs=[p[0] for r in rings for p in r];ys=[p[1] for r in rings for p in r]
    x0,y0=min(xs),min(ys);W=int((max(xs)-x0)*S)+3;H=int((max(ys)-y0)*S)+3
    im=Image.new('L',(W,H));dr=ImageDraw.Draw(im)
    for i,r in enumerate(rings): dr.polygon([((p[0]-x0)*S,(p[1]-y0)*S) for p in r],fill=0 if i else 1)
    # deepest point by erosion
    from PIL import ImageFilter
    last=im
    while True:
        n=last.filter(ImageFilter.MinFilter(3))
        if not n.getbbox(): break
        last=n
        if min(last.size)<3: break
    px=[(i%W,i//W) for i,v in enumerate(last.getdata()) if v]
    x,y=px[len(px)//2]; return x0+x/S,y0+y/S
for f in d['features']:
    p=f['properties']
    if p['level']==0: continue
    g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for r in polys:
        x,y=inside(r); pts+= [f'{x:.2f}',f'{y:.2f}']; info.append(p)
out=subprocess.run(['./mg','extract','probe','271/8','--trim','caves','--at',*pts],capture_output=True,text=True)
t=Path('scratch/probe.txt').read_text().split('\nprobe ')
print(len(t),len(info))
for b,p in zip(t,info):
    at=re.search(r'at \(([^)]*)',b)[1]
    s=[re.sub(r' \| (above the cut|TOP).*','',l.strip()) for l in b.splitlines() if re.match(r'\s+-?[\d.]+ \| \d+:',l) and 'blended' not in l]
    raw=re.search(r'raw (\S+)',b); sm=re.search(r'smoothed (\S+)',b)
    print(p['level'],p['piece'],p['h'],at,'floor',raw and raw[1],sm and sm[1],'||',' ; '.join(s))

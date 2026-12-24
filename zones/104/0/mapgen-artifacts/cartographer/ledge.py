exec(open('scratch/build.py').read().split("# --- land")[0])
from PIL import Image,ImageDraw
raw=json.load(open('scratch/raw.json'));land=shapely.from_wkt(raw['land'])
bx=box(662,990,1165,1310)
hi=ok&(nd.gaussian_filter(np.nan_to_num(hs),2)>2.9)&rast(bx)
hi=nd.binary_opening(hi,disk(4))
g=poly(hi,4,1.5,400)
L=g.boundary.intersection(land.buffer(-3)).intersection(bx.buffer(-1))
L=linemerge(L) if L.geom_type!='LineString' else L
small=unary_union([Polygon(r) for f in fs for r in shape(f['geometry']).interiors if 3<Polygon(r).area<900])
for i,l in enumerate(getattr(L,'geoms',[L])):
    if l.length<15: continue
    n=int(l.length//4);pts=[l.interpolate(j*4) for j in range(n+1)]
    s=[sl[int((p.y-Y0)*K),int((p.x-X0)*K)] for p in pts]
    w=''.join('#' if small.distance(p)<4 else '.' for p in pts)
    print(i,round(l.length),[tuple(map(round,l.coords[k])) for k in (0,-1)],'slope min/med',round(min(s)),round(np.median(s)));print('  ',w)
im=Image.open('scratch/s1.png').convert('RGB');d=ImageDraw.Draw(im)
for i,l in enumerate(getattr(L,'geoms',[L])):
    if l.length>=15:
        d.line([((x-660)*3,(y-1040)*3) for x,y in l.coords],fill='white',width=3); d.text(((l.coords[0][0]-660)*3,(l.coords[0][1]-1040)*3),str(i),fill='cyan')
for q in small.geoms: d.polygon([((x-660)*3,(y-1040)*3) for x,y in q.exterior.coords],outline='magenta')
im.save('scratch/s2.png')
json.dump([shapely.to_wkt(l) for l in getattr(L,'geoms',[L])],open('scratch/ledge.json','w'))

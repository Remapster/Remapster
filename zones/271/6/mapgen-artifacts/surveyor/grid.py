import json,subprocess,re,collections
g=json.load(open('walkable.geojson'))
def inside(x,y,rings):
    c=False
    for r in rings:
        for (a,b),(d,e) in zip(r,r[1:]):
            if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
pts=[]
for f in g['features']:
    p=f['properties']
    if p.get('level',0)<1: continue
    G=f['geometry']; polys=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    for rs in polys:
        rs=[[tuple(q[:2]) for q in r] for r in rs]
        xs=[q[0] for q in rs[0]]; ys=[q[1] for q in rs[0]]
        x=int(min(xs))+.25
        while x<max(xs):
            y=int(min(ys))+.25
            while y<max(ys):
                if inside(x,y,rs): pts.append((x,y))
                y+=.5
            x+=.5
print(len(pts))
args=[str(v) for p in pts for v in p]
o=subprocess.run(['./mg','extract','probe','271/6','--trim','cave','--r','0.2','--at']+args,capture_output=True,text=True).stdout
open('scratch/grid.txt','w').write(o)
cnt=collections.defaultdict(list)
for l in o.splitlines():
    m=re.match(r'([\d.]+) ([\d.]+) \|(.*?)\| h?',l)
    if m and 'untargeted' in m[3]:
        u=re.search(r'untargeted (-?[\d.]+)(?: to (-?[\d.]+))?',m[3]); 
        lo=float(u[1]);hi=float(u[2] or u[1]); v=[float(t) for t in re.findall(r'(?:visible|hidden|bare)[^,]*',m[3]) and re.findall(r'-?\d+\.\d',re.sub(r'untargeted[^,]*|not floor[^,]*','',m[3]))]
        cnt[(int(float(m[1])//2*2),int(float(m[2])//2*2))].append((lo,hi,max(v) if v else None))
for k,v in sorted(cnt.items()): print(k,len(v)*.25,'roof',min(a[0] for a in v),max(a[1] for a in v),'floor max',max([a[2] for a in v if a[2] is not None],default=None))

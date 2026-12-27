import sys;sys.path.insert(0,'scratch')
from base import *
from shapely.geometry import LineString
H=np.load('scratch/H.npy')[::2,::2];W=np.load('scratch/W.npy')[::2,::2]
def across(l,r=6):
    out=[]
    for t in np.arange(3,l.length-3,3):
        a,b=l.interpolate(t-2),l.interpolate(t+2);dx,dy=b.x-a.x,b.y-a.y;n=np.hypot(dx,dy) or 1;p=l.interpolate(t)
        v=[H[int(np.clip(p.y+s*r*dx/n,0,2047)),int(np.clip(p.x-s*r*dy/n,0,2047))] for s in(-1,1)]
        out.append(abs(v[0]-v[1]))
    return np.array(out)
print('PRUNED')
for e in json.load(open('scratch/pruned.json')):
    if len(e)<14:continue
    l=LineString(e);d=across(l,5)
    if len(d) and np.nanmedian(d)>2.5:print(e[0],e[-1],len(e),round(float(np.nanmedian(d)),1),end=' | ')
print('\nWALLS')
s=open('out/drawing.svg').read();di=ni.distance_transform_edt(W)
wl=Image.new('L',(2048,2048));dd=ImageDraw.Draw(wl)
for m in re.finditer(r'<path id="([^"]+)" class="rm-s-wall"[^>]*? d="([^"]+)"',s):
    c=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',m[2])]
    if ' Z' in m[2]:c.append(c[0])
    dd.line(c,fill=1);l=LineString(c);bad=[]
    d=across(l,9)
    for i,t in enumerate(np.arange(3,l.length-3,3)):
        p=l.interpolate(t)
        if di[int(p.y),int(p.x)]>3 and d[i]<2.5:bad.append((int(p.x),int(p.y)))
    if len(bad)>3:print(m[1],round(l.length),len(bad)*3,bad[0],bad[len(bad)//2],bad[-1],end=' | ')
wd=ni.distance_transform_edt(~(np.asarray(wl)>0))
print('\nDROPS')
h=np.nan_to_num(H,nan=-120);r=ni.maximum_filter(h,5)-ni.minimum_filter(h,5)
nr=ni.binary_dilation(W,iterations=5)
m=(r>3)&(wd>12)&nr
l,k=ni.label(ni.binary_dilation(m,iterations=2));
for i,o in enumerate(ni.find_objects(l),1):
    mm=(l[o]==i)&m[o];a=mm.sum()
    if a>50:print([o[1].start,o[0].start,o[1].stop,o[0].stop],int(a),'drop',round(float(r[o][mm].max()),1),end=' | ')
print('\nUNWALK')
for e in json.load(open('scratch/pruned.json')):
    if len(e)<24:continue
    l=LineString(e);u=[]
    for t in np.arange(0,l.length,1.5):
        p=l.interpolate(t);y,x=int(p.y),int(p.x)
        u.append(not W[y-1:y+2,x-1:x+2].all())
    if np.mean(u)>.6:print(e[0],e[-1],len(e),round(float(np.mean(u)),2),end=' | ')

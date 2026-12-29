t=open('scratch/coast.py').read()
t=t.replace("land[:,int(1976/f):]=0; land[:int(66/f)]=0\n","""mk=Image.fromarray(land.astype('uint8')); dr=ImageDraw.Draw(mk)
for P,v in ((CUT,0),(ADD,1)):
    for q in P: dr.polygon([(x/f,y/f) for x,y in q],fill=v)
land=np.asarray(mk)>0
land[:,int(1984/f):]=0; land[:int(66/f)]=0
# outlines
from shapely.geometry import shape,MultiPolygon
rows=[]
lab=land
for y in range(lab.shape[0]):
    r=np.flatnonzero(np.diff(np.r_[0,lab[y].astype(int),0]))
    rows+= [box(x0*f,y*f,x1*f,(y+1)*f) for x0,x1 in zip(r[::2],r[1::2])]
u=unary_union(rows).buffer(1.2).buffer(-2.4).buffer(1.2)
gs=list(getattr(u,'geoms',[u])); out=[]
for g in gs:
    if g.area<60: print('small, left out',[round(v) for v in g.bounds]); continue
    g=g.simplify(1.8)
    for ring in [g.exterior,*g.interiors]:
        if Polygon(ring).area<150 and ring is not g.exterior: print('lake left out',[round(v) for v in ring.bounds]);continue
        out.append([(round(x),round(y)) for x,y in ring.coords[:-1]])
json.dump(out,open('scratch/coast.json','w')); print(len(out),sum(map(len,out)))
""")
t=t.replace("im=Image.fromarray(o); ","""im=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),1); dd=ImageDraw.Draw(im)
for q in out: dd.line([*q,q[0]],fill=(230,0,0),width=1)
""")
open('scratch/coast.py','w').write(t)

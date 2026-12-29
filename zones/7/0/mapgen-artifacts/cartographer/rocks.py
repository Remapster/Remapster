s=open('scratch/build.py').read()
exec(s[:s.index("# ---- ledges:")])
R2=[]
for i,sl in enumerate(nd.find_objects(lab),1):
    a=(lab[sl]==i).sum()[path]
    if a<5 or a>2500: continue
    q=measure.mask_polygon(lab[sl]==i,k,(o[0]+sl[1].start/k,o[1]+sl[0].start/k)); q=max(polys(q),key=lambda z:z.area)
    if q.within(P.buffer(-2)) and not q.intersects(TOR): R2.append((a,q))

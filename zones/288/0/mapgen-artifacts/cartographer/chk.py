import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/edge.py').read())
RR=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']])
N=Polygon(newR[0],newR[1:]).buffer(0)
X=N.difference(RR.buffer(2.2)).buffer(-.4)
for p in sorted(X.geoms,key=lambda p:-p.area)[:25]: print('extra',round(p.area),[round(v) for v in p.bounds])
Y=RR.difference(N.buffer(1)).buffer(-.3)
for p in sorted(getattr(Y,'geoms',[Y]),key=lambda p:-p.area)[:12]:
    if p.area>5: print('lost',round(p.area),[round(v) for v in p.bounds])
print([f['properties'] for f in json.load(open('reachable.geojson'))['features']][:40])

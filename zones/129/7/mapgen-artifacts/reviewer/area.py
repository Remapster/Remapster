import json
d=json.load(open('walkable.geojson'))
def a(r): return abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(r,r[1:])))/2/2.56
for f in d['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        print(f.get('id'),{k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))},'outer',round(a(p[0]),1))
        for h in p[1:]:
            xs=[q[0] for q in h]; ys=[q[1] for q in h]
            print('  hole',round(a(h),1),'sq yalm',min(xs),min(ys),max(xs),max(ys))

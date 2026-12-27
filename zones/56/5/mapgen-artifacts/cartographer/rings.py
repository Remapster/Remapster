import json
d=json.load(open('walkable.geojson'))
print(d.keys(), len(d['features']))
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]))/2)
for f in d['features']:
    g=f['geometry'];p=f['properties'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    print(p)
    for pol in ps:
        for i,r in enumerate(pol):
            a=area(r)
            xs=[q[0] for q in r];ys=[q[1] for q in r]
            print('  ','outer' if i==0 else 'hole',len(r),round(a,1),[round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))])
            if p.get('level')==0 and a>8: print('     ',' '.join('%.0f,%.0f'%(q[0],q[1]) for q in r))

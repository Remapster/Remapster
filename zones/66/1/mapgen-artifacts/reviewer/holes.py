import json,math
g=json.load(open('walkable.geojson'))
S=1.6
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
for f in g['features']:
    gm=f['geometry']; ps=gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']]
    print(gm['type'],{k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))},'polys',len(ps))
    for p in ps:
        for h in p[1:]:
            xs=[c[0] for c in h];ys=[c[1] for c in h]
            print('  hole c %.0f,%.0f size %.1fx%.1f px area %.1f yalm2'%((min(xs)+max(xs))/2,(min(ys)+max(ys))/2,max(xs)-min(xs),max(ys)-min(ys),area(h)[path]))

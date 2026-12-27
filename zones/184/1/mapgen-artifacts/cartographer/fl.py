import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p=f['properties'];
    if p.get('level',p.get('lvl'))!=0 or True:
        gs=f['geometry']; polys=[gs['coordinates']] if gs['type']=='Polygon' else gs['coordinates']
        for P in polys:
            xs=[c[0] for c in P[0]];ys=[c[1] for c in P[0]]
            if (max(xs)-min(xs))*(max(ys)-min(ys))>400: print({k:v for k,v in p.items() if not isinstance(v,(list,dict))}, [round(v) for v in (min(xs),min(ys),max(xs),max(ys))], 'holes',len(P)-1, 'n',len(P[0]))

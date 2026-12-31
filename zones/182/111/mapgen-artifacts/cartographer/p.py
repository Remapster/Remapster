import json
from shapely.geometry import shape
for f in ['reachable','walkable','barriers','features']:
    d=json.load(open(f+'.geojson'))
    print('==',f,len(d['features']), {k:v for k,v in d.items() if k not in('features',)} if f!='x' else '')
    for x in d['features']:
        g=shape(x['geometry'])
        if f in('reachable','walkable') and g.area<150: continue
        pr={k:v for k,v in x['properties'].items() if len(str(v))<60}
        print(pr,g.geom_type,round(g.area),[round(v) for v in g.bounds])
        if f=='reachable':
            for p in (g.geoms if g.geom_type.startswith('Multi') else [g]):
                if p.area<150: continue
                s=p.simplify(1.5)
                print(' EXT',[tuple(round(c) for c in q) for q in s.exterior.coords])
                for r in s.interiors: print('  HOLE',[tuple(round(c) for c in q) for q in r.coords])

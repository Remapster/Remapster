import json
for f in ('walkable','reachable','barriers'):
    d=json.load(open(f+'.geojson'))
    for i,ft in enumerate(d['features']):
        s=set()
        def w(c):
            if isinstance(c[0],(int,float)):
                if 700<=c[0]<=1010 and 830<=c[1]<=970: s.add((round(c[0],1),round(c[1],1)))
            else:
                for x in c: w(x)
        w(ft['geometry']['coordinates'])
        if s: print(f,i,ft['geometry']['type'],ft.get('properties'),sorted(s))

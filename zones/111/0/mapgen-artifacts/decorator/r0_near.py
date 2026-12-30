import json,math
d=json.load(open('stops.geojson'))
def pts(f):
    g=f['geometry']['coordinates']
    while isinstance(g[0][0],list): g=g[0]
    return g
big=[f for f in d['features'] if f['properties']['kind']=='drop' and f['properties']['fall']>9]
for b in big:
    p=pts(b); c=[sum(q[i] for q in p)/len(p) for i in (0,1)]
    print('DROP',[round(x) for x in c],b['properties']['fall'],b['properties'].get('down_to'),b['properties']['length'])
    for f in d['features']:
        if f is b: continue
        m=min(math.dist(c,q) for q in pts(f))
        if m<9: print('   ',round(m,1),{k:v for k,v in f['properties'].items() if k!='stops'})

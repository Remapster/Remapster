import json
def pts(c):
    if isinstance(c[0], (int, float)):
        yield c
    else:
        for y in c:
            yield from pts(y)
for f in ['stops', 'features', 'reachable']:
    d = json.load(open(f + '.geojson'))
    print('==', f, str({k: v for k, v in d.items() if k != 'features'})[:900], len(d['features']))
    for x in d['features']:
        p = list(pts(x['geometry']['coordinates']))
        a = [q[0] for q in p]; b = [q[1] for q in p]
        print(x['properties'], [round(v, 1) for v in (min(a), min(b), max(a), max(b))], len(p), p[:10] if f == 'stops' else '')

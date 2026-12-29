import json
d=json.load(open('walkable.geojson'))
print({k:(v if k!='features' else len(v)) for k,v in d.items()})
fs=d['features']
for f in fs[:3]: print(f['properties'], f['geometry']['type'])
def bb(g):
    cs=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    p=[q for c in cs for q in c[0]]
    return [round(min(a[0] for a in p)),round(min(a[1] for a in p)),round(max(a[0] for a in p)),round(max(a[1] for a in p))]
rows=[]
for f in fs:
    p=f['properties']; rows.append((p.get('area') or p.get('area_yalm2') or 0,bb(f['geometry']),p))
rows.sort(key=lambda r:-r[0])
for r in rows[:45]: print(r[0],r[1],{k:v for k,v in r[2].items() if k not in('area',)})

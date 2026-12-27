import json,collections
g=json.load(open('walkable.geojson'))
fs=g['features'];print(len(fs),{k:(v if len(str(v))<150 else '..') for k,v in fs[0]['properties'].items()},fs[0]['geometry']['type'])
print(collections.Counter(tuple(sorted(f['properties'])) for f in fs))

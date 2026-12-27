import json
exec(open('scratch/pit.py').read().split("for f in")[0])
for f in d['features']:
    if f['properties'].get('piece')==0 and f['properties'].get('kind')=='walkable':
        g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        for j in range(4*232,4*241):
            y=j/4+.12
            print('%.2f '%y+''.join('#' if any(inside(x/4+.12,y,p[0]) and not any(inside(x/4+.12,y,h) for h in p[1:]) for p in ps) else '.' for x in range(4*247,4*258)))

# heights of walkable floor beside the basins and the drops, by map
import json
for m in (3,4,5,6,7,8,9,10):
    g=json.load(open(f'maps/{m}/walkable.geojson'))
    print(m,[(f['properties'].get('level'),f['properties']['h'],f['properties'].get('piece'),f['geometry']['type']) for f in g['features']][:14])

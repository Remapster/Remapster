import json
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'], g['features'][5]['properties'])

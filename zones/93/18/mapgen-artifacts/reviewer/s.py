import json
print(open('heightmap.mine.json').read()[:1500]); print(json.dumps(json.load(open('walkable.geojson')))[:800])

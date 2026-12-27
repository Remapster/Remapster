import json
from PIL import Image
for t in ('tunnel','under-terrace'):
    print(t, json.dumps(json.load(open(f'heightmap.{t}.json')))[:700], Image.open(f'heightmap.{t}.webp').size)

import json;d=json.load(open('heightmap.caves.json'));print({k:(v if len(str(v))<200 else '..') for k,v in d.items()})

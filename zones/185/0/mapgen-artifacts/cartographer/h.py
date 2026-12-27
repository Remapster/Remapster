import json
d=json.load(open('heightmap.street.json'));print({k:(v if len(str(v))<200 else type(v)) for k,v in d.items()})

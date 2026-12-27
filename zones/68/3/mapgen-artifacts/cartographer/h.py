import json
d=json.load(open('heightmap.tunnels.json')); print({k:(v if len(str(v))<200 else type(v).__name__+str(len(v))) for k,v in d.items()})

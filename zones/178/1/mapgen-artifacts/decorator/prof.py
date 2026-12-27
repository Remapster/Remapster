import json,math
d=json.load(open('heightmap.halls.json')); print({k:(v if not isinstance(v,(list,dict)) or len(str(v))<200 else type(v).__name__) for k,v in d.items()})

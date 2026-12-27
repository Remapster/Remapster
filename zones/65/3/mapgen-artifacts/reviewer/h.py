import json,sys
d=json.load(open('heightmap.camp.json')); print({k:(v if not isinstance(v,(list,dict,str)) or len(str(v))<200 else type(v).__name__) for k,v in d.items()})

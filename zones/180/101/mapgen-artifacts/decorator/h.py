import json,sys
sys.path.insert(0,'.')
d=json.load(open('heightmap.arena.json'))
print({k:(v if not isinstance(v,(list,dict)) or len(str(v))<200 else (type(v).__name__,len(v))) for k,v in d.items()})

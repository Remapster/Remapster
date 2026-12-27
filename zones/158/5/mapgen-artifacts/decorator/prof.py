import json,math
for t in ("turn-3","turn-5"):
    j=json.load(open(f"heightmap.{t}.json"))
    print(t,{k:(v if not isinstance(v,(list,dict)) or len(str(v))<200 else type(v).__name__) for k,v in j.items()})

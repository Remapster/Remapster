import json
t=json.load(open("scratch/with-root-op.json")); o=t["trims"][0]["ops"]
o[13]["box"]=[195,236,300,320]; o[13]["h"]=[-28.4,-26.0]
json.dump(t,open("scratch/c.json","w"),indent=1)

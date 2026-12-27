import json
d=json.load(open("out/trim.json"));g,ga=d["trims"]
nf=[o for o in g["ops"] if o["op"]=="notfloor"]
g["ops"]=[o for o in g["ops"] if o["op"]!="notfloor"]+[
 {"op":"notfloor","box":[186,208,269,326],"h":[2.7,9],"why":"cornices, lintels and wall tops of the corridors, cells, square corridor and kitchen; the floor there is at 0"},
 {"op":"notfloor","box":[155,283,186,308],"h":[3.4,9],"why":"cornices of the south-western corridor; its floor is at 0 to 2"},
 {"op":"notfloor","box":[304,250,337,303],"h":[2.7,9],"why":"cornices of the corridor north of the big hall and of the hall's northern end; the floor there is at 0"},
 {"op":"notfloor","box":[289,337,337,357],"h":[2.7,9],"why":"cornices of the passage to map 1 and of the hall's southern end; the floor there is at 0"},
]+nf[4:]
ga["target"][0]={"source":"main","box":[291,303,325.2,337],"h":[2.6,9.7]}
ga["target"].insert(0,{"source":"main","box":[272,316,291,324],"h":[8,9.7]})
json.dump(d,open("out/trim.json","w"),indent=1)

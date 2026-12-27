import json
p='out/trim.json'; d=json.load(open(p)); a,b=d['trims']
k={"op":"keep","ids":["0:126","0:127","0:129"],"why":"the three large boulders across the north hall: whole, not sliced open by the cut"}
a['ops'].insert(1,k); b['ops'].insert(1,dict(k))
a['exclude'][0]['h']=[8,16]
b['target']=[{"source":"main","box":[240,190,330,256],"h":[8,18.5]}]
json.dump(d,open(p,'w'),indent=1)

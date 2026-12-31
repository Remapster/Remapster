import json
p='out/trim.json'; d=json.load(open(p)); t=d['trims'][0]
W="the data has no floor on them"
t['ops']=t['ops'][:2]+[
 {"op":"drop","box":[140,225,184,440],"h":[-250,90],"why":"broken walkways and floating rocks in the west: "+W},
 {"op":"drop","box":[184,363,200,440],"h":[-250,90],"why":"the rest of the same walkway and rock, south of where the arena's walkway breaks off: "+W},
 {"op":"drop","box":[336,300,425,445],"h":[-250,90],"why":"floating islands in the south-east, far below or above the arena: "+W},
 {"op":"drop","box":[366,118,405,250],"h":[-250,90],"why":"the separate terrace at L-6 to L-8 and a floating rock north of it: "+W},
 {"op":"drop","box":[314,118,366,170],"h":[-250,90],"why":"floating rocks in the north-east: "+W},
 {"op":"drop","ids":["0:3396","0:3397","0:3400","0:3402","0:3403"],"why":"floating rocks 40 yalms and more under the north-east corner, which looked like more floor at its edge"}]
t["ops"][0]["why"]="the floating rocks, the high terrace over K-8 and the tree crowns over the floor"
json.dump(d,open(p,'w'),indent=1)

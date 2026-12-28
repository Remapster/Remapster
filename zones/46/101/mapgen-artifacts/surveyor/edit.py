import json
p='out/trim.json';d=json.load(open(p))
c=d['trims'][0]
boxes=[[206,217,230,293],[282,217,300,243]]
h=[2.0,2.8]
c['exclude']=[{"source":"main","box":b,"h":h} for b in boxes]
ops=[dict(c['ops'][0]),{"op":"drop","ids":["0:215","0:216","0:217"],"why":"the three crate stacks of the hold; the game has them as doors, so its floor runs on under them"},
{"op":"drop","names":["rope01","rope03"],"why":"the ropes that tie the crates down"}]
d['trims'].append({"name":"under-crates","why":"the floor of the hold under the crate stacks, which cabins shows with the crates standing",
"target":[{"source":"main","level":0,"box":b,"h":h} for b in boxes],"ops":ops})
json.dump(d,open(p,'w'),indent=1)

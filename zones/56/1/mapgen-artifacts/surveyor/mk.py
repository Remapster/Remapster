import json
halls={"north":[249.4,193.4,262.6,202.5],"middle":[249.4,261.6,262.6,270.3],"west":[185.5,241.4,194.4,254.6],"east":[317.6,241.4,326.5,254.6],"south":[257.3,309.5,262.7,318.4]}
nf=[{"op":"notfloor","names":["pai_k_mon00","_pai_k_nuno"],"why":"the tops of the five gate arches and the banners on them, nobody walks there"},
    {"op":"notfloor","box":[185,193,327,319],"h":[22.4,30],"why":"the hoist beams over the storage pens, a hand wide; the highest deck is at 19.3"}]
ceil={"op":"cut","above":3,"why":"the rock ceiling over the tunnels and halls"}
g=[dict(ceil)]
for n,b in halls.items(): g.append({"op":"cut","h":18.6,"box":b,"why":f"the wooden deck over the cells of the {n} hall, at 19.2; cells below at 16.3"})
g.append({"op":"keep","names":["ra_kaidan01"],"why":"the stairs up to the decks: they start on this floor"})
t={"format":"remapster-trim/2","trims":[
 {"name":"ground","why":"the tunnels, the five halls and the cells in the storage pens under the wooden decks","target":[{"source":"main","level":0}],"ops":g+nf},
 {"name":"decks","why":"the wooden decks on the storage pens, over the cells, with the stairs up","target":[{"source":"main","level":1}],"ops":[dict(ceil)]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

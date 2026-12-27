import json
B=[[177,209.5,207,219],[177,245,191,253.6],[257,293,271,301.6],[241,309,255,317.6],[225,325,239,333.6]]
H=[18.4,24]
sel=[{"source":"main","box":b,"h":H} for b in B]
t={"format":"remapster-trim/2","trims":[
 {"name":"ground","why":"the whole map as people walk it: the cavern with its two rope bridges, the tunnels, and the ground of the six store chambers, also under their lofts",
  "target":[{"source":"main"}],"exclude":sel,
  "ops":[{"op":"cut","above":2,"why":"the rock roofs over tunnels, chambers and cavern edge; in the store chambers also the lofts, which the trim lofts shows"},
         {"op":"notfloor","box":[271,263,287,272],"h":[40,80],"why":"the top of the cliff at the cavern's south-east rim, 40 yalms and more over the floor: nobody can reach it"}]},
 {"name":"lofts","why":"the twelve wooden lofts, two in each store chamber, about 3 yalms over the ground, with the stairs up to them",
  "target":sel,
  "ops":[{"op":"cut","above":3,"why":"the rock roofs over the lofts"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)

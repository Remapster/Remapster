import json
K="the pillar's solid body between the stands, up to the archway through which the upper ledge passes"
pil=[("0:54",[238,150.5,268,192]),("0:53",[238,190,268,290.5]),("0:48",[195.5,176,232,214]),("0:47",[195.5,227,232,265]),("0:49",[274,227,311,265]),("0:55",[274,176,311,214])]
nf=[{"op":"notfloor","box":[130,100,380,412],"h":[34.6,80],"why":"nothing over 34.6 yalms is walked on: the stands, the ledge and the south way lie at 33 to 34; above are the sloping hall wall, gate arches, tunnel roofs, pillar tops and the dome's ring"},
{"op":"notfloor","names":["divmdl_001","divmdl_003","piller01","piller02"],"h":[25.5,80],"why":"the backs of the six great pillars, arms that rise out of the hall between the stands, with sheer sides"},
{"op":"notfloor","names":["gar_tougi_wp01"],"h":[22,32],"why":"the ledge on the wall of the north-east chamber, 5 yalms over its floor"}]
nf+=[{"op":"notfloor","box":[246.4,b0,260.4,b1],"h":[22.5,32.7],"why":"the ends of the stands' steps, which run on inside the solid "+n+" pillar behind its sheer sides"} for b0,b1,n in [(149.4,177,"north"),(264,291.2,"south")]]
dr=[{"op":"drop","names":["roof","roof2"],"why":"the dome over the whole arena"},
{"op":"drop","names":["divmdl_000","divmdl_002"],"why":"the upper ends of the six great pillars, up under the dome"},
{"op":"drop","names":["piller01","piller02"],"why":"the overhanging fronts of the great pillars, which hide the edge of the arena floor"},
{"op":"drop","names":["piller03","piller04"],"why":"the pointed pendants hanging from the hall wall"}]
way={"source":"main","box":[279.5,144,374,207],"h":[18.5,22.88]}
t=[{"name":"arena","why":"the arena floor, the stands with their stair, ledge and gates, and the south way with its chamber",
"target":[{"source":"main"}],"exclude":[{"source":"main","box":[279.5,174,326,207],"h":[18.5,22.88]}],
"ops":nf+dr+[{"op":"cut","above":3,"why":"gate arches, hall wall, tunnel and chamber roofs over the floor"}]+[{"op":"keep","ids":[i],"box":b,"why":K} for i,b in pil]},
{"name":"lower-way","why":"the north-east way under the sixth pillar, the stands and the ledge, from the arena floor to its round chamber",
"target":[way],"ops":dr+[{"op":"cut","above":2.6,"why":"the pillar, the stands, the ledge and the tunnel's own roof over the way"}]}]
json.dump({"format":"remapster-trim/2","trims":t},open("out/trim.json","w"),indent=1)

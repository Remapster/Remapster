import json
low=[([240,203.5,280,238],[2,20]),([244,198.5,252.5,203.5],[2,20]),([232.6,230.5,240,238],[2,20]),
 ([272.5,145,287,180.5],[-3,5]),([278,259.5,286,267.5],[-1,5]),([258.5,249,267,255],[1,4.5]),
 ([293,192,298,201],[-1,5]),([181.5,245,187.5,253],[-4,3])]
sel=[{"box":b,"h":h} for b,h in low]
t={"format":"remapster-trim/2","trims":[
 {"name":"field","why":"the open ground with its bridges, huts and side caves, and the tunnel from the plateau hut down through the south hill",
  "target":[{"source":"main"},{"source":"sub"}],"exclude":sel,
  "ops":[{"op":"cut","above":3,"why":"tree crowns, tent roofs, the two hut roofs, the rock over the side caves and over the south hill's tunnel"},
         {"op":"keep","ids":["0:129","0:130","0:134","0:103"],"why":"solid hill over the caves, which the caves trim shows: no floor of this trim lies under it"}]},
 {"name":"caves","why":"floor that lies under other floor: the plateau's caves, the north tunnel and its basin, the side caves under hut, hill and rock pillar, the river bank under the earth bridge",
  "target":sel,
  "ops":[{"op":"cut","above":3,"why":"the ground over the caves"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

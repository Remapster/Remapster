import json
low=[{"source":"main","box":b,"h":h} for b,h in [
 ([250,330,270,339],[2,8]),([306,276,313,292],[2,8]),([312.6,346.8,320.2,366],[0,8]),([320.2,354.8,330.2,360],[0,8]),
 ([282,266,302,281],[-14.5,-7]),([327,338,350,353],[-14.5,-7]),
 ([239.9,265.8,250.4,269.4],[-10.5,1]),([228,235.6,231.4,242.3],[-12,-6])]]
t={"format":"remapster-trim/2","trims":[
 {"name":"jungle","why":"the ways and clearings of the jungle, open to the sky, and the upper terraces of the temples",
  "target":[{"source":"main"}],"exclude":low,
  "ops":[{"op":"cut","above":3,"why":"the leaf roof, trees and tunnel ceilings over the ways"}]},
 {"name":"below","why":"floor under other floor: the temple corridors under the three terraces, the two caves under the clearings, and the ground under the raised tunnel and the log at G-8 and H-8",
  "target":low,
  "ops":[{"op":"cut","above":3,"why":"the terraces, the ground and the tunnel over these ways"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)

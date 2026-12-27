import json
w="flat collision slab 3 yalms under the halls: a square block, nothing drawn on it on any map of the zone"
nf=[{"op":"notfloor","box":b,"h":[-3.2,-2.8],"why":w} for b in ([208,192,240,208],[224,208,240,224],[208,224,256,272],[176,272,208,288])]
c="tops of the corridor and hall ceilings, one storey over the real floor"
nf+=[{"op":"notfloor","box":b,"h":h,"why":c} for b,h in (([188,176,288,304],[6.4,7.2]),([294,208,298,216],[6.4,7.2]),([272,182,290,190],[12.8,13.2]),([306,194,320,206],[12.8,13.2]))]
nf+=[{"op":"notfloor","ids":["0:6000","0:6007","0:6008"],"why":"roofs of two open huts in the cave"},
{"op":"drop","ids":["0:6000","0:6007","0:6008"],"why":"roofs of two open huts in the cave, over their wooden floors"},
{"op":"cut","above":3,"why":"ceilings and vaults over halls, corridors and caves"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"citadel","why":"all floors of the map without their ceilings: no real floor lies over another","target":[{"source":"main"}],"ops":nf}]},open("out/trim.json","w"),indent=1)

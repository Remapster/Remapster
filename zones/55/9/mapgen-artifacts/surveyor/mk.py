import json
S=[([273.1,164.4,280.6,170.0],[0.1,6.2],["0:1788","0:1791","0:2165"],"the boulder at the bow of the east wreck"),
([225.4,202.3,233.1,207.7],[0,7.5],["0:1781"],"the boulder at the stern of the west wreck"),
([204.3,227.3,210.0,233.7],[0.3,6.7],["0:1783"],"the boulder at the bow of the west wreck"),
([238.4,168.8,242.8,172.5],[3.4,10.6],["0:3949","0:5820"],"the south foot of the north rock stack"),
([256.9,178.4,265.8,189.4],[7.0,8.6],["0:4028","0:4833","0:4557","0:3205","0:3198"],"the stern deck of the east wreck"),
([214.9,206.2,225.5,216.4],[6.9,8.6],["0:4814","0:4079","0:4570","0:4574","0:4577"],"the stern deck of the west wreck")]
sel=[{"source":"main","level":0,"box":b,"h":h} for b,h,_,_ in S]
cut={"op":"cut","above":3}
t={"format":"remapster-trim/2","trims":[
{"name":"island","why":"the whole atoll as people walk it: islets, plank bridges, both wrecks and the caves","target":[{"source":"main"}],"exclude":sel,
 "ops":[dict(cut,why="cliffs, palms, masts and cave ceilings over the floor")]},
{"name":"buried","why":"only for the cover: ground inside three boulders and a rock stack, and the closed hollows under the stern decks; nobody gets in","target":sel,
 "ops":[dict(cut,why="cliffs, masts and sails over the wrecks and boulders")]+[{"op":"drop","ids":i,"box":b,"why":w+": lies over the floor this trim shows"} for b,_,i,w in S]}]}
json.dump(t,open("out/trim.json","w"),indent=1)

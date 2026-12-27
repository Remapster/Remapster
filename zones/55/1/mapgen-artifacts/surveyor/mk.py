import json
G=[("0:3948","west gate"),("0:3947","east gate"),("0:3946","middle gate"),("0:1288","south gate")]
buried=[([216,255.6,224.2,263.6],[5.5,9],"west gate, inland rock"),([211,262.5,214.3,267.5],[1,9],"west gate, seaward rock"),([273.4,240.5,282.2,250.9],[2.4,9],"east gate"),
([236.8,272,245.3,286.3],[0.3,10],"middle gate"),([244.8,326,255.2,333.7],[4,10],"south gate, south rock"),([244.8,320.3,252.9,323.2],[0.3,6],"south gate, north rock"),
([248.1,274.8,255.3,280.8],[0.2,4],"rock beside the middle gate"),([293.4,257,300.7,266.4],[0.1,5.2],"rock ramp up to the bow of the ship"),([293,292,301,300.7],[0,5],"rock ramp up to the stern of the ship")]
ops=[{"op":"cut","above":3,"why":"cave ceilings, cliff tops and the masts and sails of the ship, over the floor"},
{"op":"keep","ids":[g for g,_ in G]+["0:5827","0:2153","0:1823","0:1822","0:1773","0:6412","0:253"],"why":"solid boulders and rock pillars the game map draws as shapes; cut at 3 yalms they would be hollow rings"},
{"op":"keep","ids":["0:1809","0:3808"],"why":"rock ramps people climb to the ship"},
{"op":"notfloor","ids":[g for g,_ in G]+["0:5827","0:2153","0:1823"],"h":[8.5,30],"why":"tops of the boulders: hilltops nobody can reach"}]
for b,h,w in buried: ops.append({"op":"notfloor","box":b,"h":h,"why":"ground that runs on inside solid rock, nobody walks there: "+w})
ops.append({"op":"notfloor","box":[192.5,304,209.5,320.5],"h":[8,40],"why":"stepped tops of the cliff rocks at the west end of the south beach: hilltops"})
ops.append({"op":"notfloor","box":[263.8,212,279.5,225.1],"h":[7.5,17],"why":"the broken ship in the water: one flat plate of collision at 8 yalms, wider than its deck, 7 yalms over the beach and with no way up; the game map does not draw it"})
json.dump({"format":"remapster-trim/2","trims":[{"name":"atoll","why":"the beaches, the caves with their ceilings off, the plank bridges and the ship people cross","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)

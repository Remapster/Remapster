import json
T=[166,298,204,340]
opt=[184,225,230,257]; aur=[334,182,381,213]
terr=[{"source":"main","box":opt,"h":[8.5,13]},{"source":"main","box":aur,"h":[3.6,8]},{"source":"main","box":T,"h":[5.9,12]}]
trees={"op":"drop","names":["_win_*"],"why":"tree tops, trunks and shrubs over the banks and the street"}
hill={"op":"keep","ids":["0:41","0:43","0:89"],"why":"the grass hills beside the road at Odin's Gate and west of the hostel: they hide no floor and their feet are the walls of the way"}
hostel={"op":"keep","ids":["0:228","0:229","0:1456","0:1457"],"why":"the two buildings of the Acolyte Hostel, which the game map draws; no floor lies in or under them"}
nf=[{"op":"notfloor","box":b,"h":[5.9,12],"why":w+": roof and eaves, no floor"} for b,w in (([133,264,149.2,284.5],"west shop of the Culinarians' Guild"),([148.6,258.5,164.5,278.5],"east shop of the Culinarians' Guild"),([244.5,266.5,265,280.5],"Ensasa's Catalyst Shop"))]
nf.append({"op":"notfloor","ids":["0:246","0:247","0:314","0:315","0:248","0:316"],"h":[7,21],"why":"roofs, grass eaves and posts of tavern and hostelry"})
nf.append({"op":"notfloor","ids":["0:%d"%i for i in range(284,296)],"why":"the lamp stands at the corners of Optistery and Aurastery, ornaments"})
d={"format":"remapster-trim/2","trims":[
{"name":"street","why":"Streets, squares, ponds, the shops, the halls inside Optistery and Aurastery and the lower storeys of tavern and hostelry",
"target":[{"source":"main"},{"source":"sub"}],"exclude":[{"source":"sa386"},{"source":"sa387"}]+terr,
"ops":[{"op":"cut","above":3,"why":"roofs, ceilings and upper floors over the street and the shops"},trees,hill,hostel]+nf},
{"name":"upper","why":"The floors above the street: the terraces on Optistery and Aurastery with the bridges between their halves, and the upper storeys and landings of tavern and hostelry",
"target":[{"source":"sa386"},{"source":"sa387"}]+terr,
"ops":[{"op":"cut","above":3,"why":"roofs over the upper rooms, and the domes on the terraces"},trees]}]}
json.dump(d,open('out/trim.json','w'),indent=1)

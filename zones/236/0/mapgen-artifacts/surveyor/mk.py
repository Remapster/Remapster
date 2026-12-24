import json
tents={"op":"notfloor","names":["tent_b_h","tent_a_h","tent_bin_h"],"why":"market awnings: canopy tops are no floor (F-05)"}
ship={"op":"scenery","box":[238.5,257.2,262.6,283],"h":[-8.5,-3.0],"why":"the airship at its quay: the cabin (room 315) and a deck without any surface in the data; not floor (F-05), and the game map draws no ship"}
eaves={"op":"notfloor","names":["wear","ship_com"],"h":[5.5,10],"why":"the eaves and porch roofs of the warehouses and the agency are roofs, not floor"}
wh=[[185,172,199,193.5],[201,172,215,193.5]]
P=[ # box, h of the lower floor
 ("the tunnel under Harbor Way",[247.6,182.6,251.6,207.4],[-5.2,-4.4]),
 ("the yard under the loading platform",[267.6,163.2,277.8,170.2],[-5.2,-3.7]),
 ("the street under the landing of the stairs",[326,223.6,336.4,232],[-7.8,-3.8]),
]
street={"name":"street","why":"the streets, stairs and squares as people see them from above, with the shops and the upper storeys of the agency and the two warehouses",
 "target":[{"source":"main"},{"source":"sub"}],
 "exclude":[{"box":b,"h":h} for _,b,h in P]+[
  {"source":"sa317","h":[-5,1.9]},{"source":"sa320","h":[-5,1.9]},{"source":"sa316","h":[-2.5,2.4]}],
 "ops":[
  {"op":"cut","above":3,"why":"roofs of the shops and the agency, and the beams over the drawbridge's ends"},
  *[{"op":"cut","h":5.0,"box":b,"why":"warehouse roof and its eaves; the upper storey's floor at 2.3 stays"} for b in wh],
  {"op":"keep","ids":["0:192","0:193"],"why":"the ore heaps north of the yard, which the game map draws; the cut slices them open"},
  {"op":"keep","box":[299,253,331,271],"h":[-9,2],"overlap":True,"why":"the stone piers at both ends of the drawbridge: the game map draws them and they hide no floor"},
  {"op":"keep","box":[299,337,331,355],"h":[-9,2],"overlap":True,"why":"the same piers at the south end"},
  {"op":"keep","ids":["0:19","0:380"],"why":"the foot of the quay's crane, which the game map draws"},
  {"op":"keep","names":["tent_a_h","tent_b_h","tent_bin_h"],"why":"the market awnings, which the game map draws; the ground under five of them shows in the lower trim"},
  tents,eaves,ship]}
lower={"name":"lower","why":"the floor that lies under other floor: the lower storeys of the agency and the two warehouses, the tunnel under Harbor Way, and the ground under the loading platform, the stairs' landing and the awnings",
 "target":[{"source":"main"},{"source":"sub"}],
 "exclude":[{"box":P[0][1],"h":[2,5]},{"box":P[1][1],"h":[-3.6,0]},{"box":P[2][1],"h":[0,4]},
  {"source":"sa317","h":[1.9,8]},{"source":"sa320","h":[1.9,8]},{"source":"sa316","h":[2.4,10]}],
 "ops":[
  {"op":"cut","above":3,"why":"roofs, as in the street trim, and what lies over the tunnel and under-stairs floor: Harbor Way and the landing"},
  *[{"op":"cut","h":2.2,"box":b,"why":"roof and upper storey of the warehouse"} for b in wh],
  {"op":"cut","h":2.4,"box":[195.5,204.3,224.5,227.6],"why":"roof, porch roofs and upper storey of the agency"},
  {"op":"cut","h":-3.0,"box":P[1][1],"why":"the loading platform over the yard"},
  {"op":"keep","ids":["0:192","0:193"],"why":"the ore heaps north of the yard, which the game map draws; the cut slices them open"},
  {"op":"keep","box":[299,253,331,271],"h":[-9,2],"overlap":True,"why":"the stone piers at both ends of the drawbridge: the game map draws them and they hide no floor"},
  {"op":"keep","box":[299,337,331,355],"h":[-9,2],"overlap":True,"why":"the same piers at the south end"},
  {"op":"keep","ids":["0:19","0:380","0:109","0:110"],"why":"the crane's foot and two awnings, as in the street trim"},
  {"op":"drop","names":["tent_b_h","tent_bin_h"],"why":"market awnings over the ground"},
  tents,eaves,ship]}
json.dump({"format":"remapster-trim/2","trims":[street,lower]},open('out/trim.json','w'),indent=1)

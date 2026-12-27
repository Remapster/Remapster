import json
S={"source":"main"}
br={"big bridges":[[223,279.5,225.2,296.5],[198.3,307.6,217.5,319.3]]}
tun=[[181,236,197,245.2],[245,219,261,228],[331,188,347,197],[362.5,251,372.5,267]]
rooms=[[174.4,286.4,183.2,295.3],[174.4,232.7,183.3,241.6],[248.7,328.7,257.7,337.6],[328.7,174.4,337.6,183.3],[205.6,216.8,215.3,225.8],[302.4,174.4,311.3,183.3],[264.7,286.4,273.6,295.3],[324.8,219.8,331.2,230.5],[286.4,264.7,295.3,273.6],[286.4,206.4,295.3,215.3],[190.4,190.4,199.3,199.3],[248.7,190.4,257.6,199.3],[248.7,269,257.7,279.3],[324.8,265.5,332.4,276.8],[184.7,344.7,193.8,353.5],[158,344.7,167.3,353.6]]
t={"format":"remapster-trim/2","trims":[
{"name":"surface","why":"the open ground, the mud ways, the bridges and the huts","target":[{**S,"h":[-1.6,40]}],
 "exclude":[{**S,"box":b,"h":[-2,0.6]} for b in br["big bridges"]]+[{**S,"box":b,"h":[-2,2.7]} for b in rooms],
 "ops":[{"op":"drop","names":["_be_w*"],"why":"trees, reeds and grass: they stand on the floor and hide it"},
  {"op":"drop","names":["be_iwa01*","be_iwa02*","be_iwa03*","be_iwa04*","be_iwa05*"],"why":"small loose rocks, up to 5 yalm across, standing on the floor; the large boulders (be_iwa06) stay, people walk round them"},
  {"op":"notfloor","names":["be_iwa*"],"why":"tops of rocks and boulders, 1 to 3 yalm high with steep sides: nobody gets up"},
  {"op":"notfloor","names":["_home_h","_home_entotu_h","tetu_ro","tetu_asiba"],"why":"roofs and chimneys of the huts and the platforms round the furnaces"},
  {"op":"notfloor","box":[110,150,410,370],"h":[5,20],"why":"the hills behind the cliff round the fort, and the tongue of hill between its parts: about 3 yalm of rock face all along, nobody gets up, and the game map leaves them out"}]},
{"name":"burrows","why":"the 16 rooms under the ground and their ways in, the four stairways down to map 15, and the mud ways they start from, also under the bridges","target":[{**S,"h":[-15,0]}],
 "ops":[{"op":"cut","h":0,"why":"the ground over the rooms and stairways, and the bridges over the mud: the mud lies at -1, the ground at 3"}]
 +[{"op":"cut","above":3,"box":b,"why":"the tunnel roof over the stairway down to map 15"} for b in tun]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

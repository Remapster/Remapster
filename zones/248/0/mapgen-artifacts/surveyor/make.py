import json
hills=[([245,110,290.5,244],[15.2,27],"cliffs and grass either side of the gate road; the road is 14.5"),
([184,244,268,276],[12.5,27],"grass terraces and hills north-west of the town; the street below is 10.6"),
([196,276,237,281],[12.5,27],"edge of the grass terrace over the Mayor's yard"),
([184,276,199,302],[12.5,27],"cliff west of the Mayor's Residence"),
([184,302,211,342],[5,27],"headland west of the harbour"),
([276,240,290.5,261],[15.7,27],"palm terrace between gate square and inn"),
([290.5,190,321,257],[16,27],"hill north of the inn; its yard is 14.6"),
([310,257,321,300],[16,27],"hill east of the inn"),
([289,286,310,300],[16,27],"hill south of the inn's yard"),
([290.5,300,321,342],[5,27],"headland east of the harbour; the quay is 2.5")]
nf=[{"op":"notfloor","box":b,"h":h,"why":"hilltop nobody can reach: "+w} for b,h,w in hills]
nf+=[{"op":"notfloor","box":[284.5,260.5,309.8,283.2],"h":[19.6,20.6],"why":"roof of the inn, no stair leads up"},
{"op":"notfloor","box":[196.5,283,220.5,305.5],"h":[15.6,16.6],"why":"roof of the Mayor's Residence, no stair leads up"},
{"op":"notfloor","box":[273,309.3,282,317.5],"h":[5.3,7],"why":"roof and canopies of the Sea Travel Agency hut"},
{"op":"notfloor","box":[302.5,282.5,306.3,284.6],"h":[17.9,18.8],"why":"porch roof of the inn"},
{"op":"notfloor","box":[207,284,210.6,288],"h":[13.9,15.6],"why":"porch roof of the Mayor's Residence"},
{"op":"notfloor","box":[237.8,280,239.5,283.8],"h":[10,11.7],"why":"porch roof of the west guild house"},
{"op":"notfloor","box":[273.2,280,274.9,283.8],"h":[10,11.7],"why":"porch roof of the east guild house"}]
roof=[{"source":"main","box":[239.3,276.8,273.3,301.3],"h":[11.6,12.6]}]
stairs=[{"source":"main","box":[239.2,273.6,249.4,277],"h":[6.4,12.1]},{"source":"main","box":[263.2,273.6,273.7,277],"h":[6.4,12.1]}]
palms={"op":"drop","names":["_sel_w01_m","_sel_w01b_m","_sel_w05_h"],"why":"palm crowns over the ground"}
T={"format":"remapster-trim/2","trims":[
{"name":"street","why":"the streets, quays and pier, with the four houses opened to their rooms","target":[{"source":"main","level":0},{"source":"sub"}],"exclude":roof,
 "ops":nf+[palms,{"op":"cut","above":3,"why":"roofs and upper walls of the houses, and the footbridge between the guild roofs"}]},
{"name":"roofs","why":"the roofs of the two guild houses, which people walk on, their stairs and the footbridge between them","target":roof+stairs,
 "ops":[]}]}
json.dump(T,open('out/trim.json','w'),indent=1)

import json
R="iwa07, the tall rock at K-9"
buried=[("0:3784",[334.4,273.9,339.3,279.0],[3.3,5.7],R),
("0:3784",[334.3,275.5,339.5,277.5],[0,3.4],R+", its foot"),
("0:3780",[336.0,271.7,339.9,272.9],[0,2.5],"iwa03, the saddle north of the tall rock, its south edge"),
("0:3780",[332.9,272.3,336.0,273.4],[0,2.6],"iwa03, the same south edge, west part"),
("0:3780",[336.6,266.8,340.6,270.6],[0,2.3],"iwa03, the same saddle, its north edge"),
("0:1846",[256.5,281.7,260.8,284.2],[0,3.5],"join00, the mound up to the south wreck"),
("0:1846",[256.5,284.2,262.3,286.7],[0,3.5],"join00, the same mound"),
("0:3798",[256.8,224.6,264.0,228.3],[0,3.6],"join00, the mound up to the north wreck"),
("0:3779",[261.2,236.6,269.1,238.5],[0,2.3],"iwa03, the saddle at H-7"),
("0:1585",[171.2,256.9,175.5,260.2],[0,4.5],"iwa09, the pillar at E-8"),
("0:1243",[171.0,255.2,172.9,256.3],[0,2.3],"iwa03, the saddle at the foot of that pillar"),
("0:3773",[209.2,235.6,213.0,238.9],[0,2.4],"iwa03, the saddle at G-7")]
ops=[{"op":"drop","ids":["0:3362","0:3797","0:1098","0:3801"],"why":"masts and yards of the two wrecks, over their open decks"},
{"op":"notfloor","box":[231,219,258,236],"h":[18,65],"why":"yards and mast tops of the north wreck"},
{"op":"notfloor","box":[240,286,265,309],"h":[18,65],"why":"yards and mast tops of the south wreck"},
{"op":"notfloor","box":[232,227.8,237.6,234],"h":[6.5,9.0],"why":"hollow of the north wreck under its stern deck: a closed hull, its door has nothing behind it"},
{"op":"notfloor","box":[241.5,301.4,247.4,308.2],"h":[6.5,9.0],"why":"hollow of the south wreck under its stern deck, the same hull"}]
ops+=[{"op":"notfloor","box":b,"h":h,"why":f"islet ground buried inside solid rock {i} ({w}); the rock itself stays"} for i,b,h,w in buried]
ops+=[{"op":"notfloor","box":b,"h":h,"why":w} for b,h,w in [
([169,234,188,245],[11.5,80],"tops of the big rock on the north-west islet (E-7, F-7), steep all round; the game map draws it as a closed loop"),
([201,282,230,294],[11.5,80],"tops of the rock with the arch (F-9, G-9), steep all round; the game map draws it as a closed loop"),
([299,275,310,294],[11.5,80],"tops of the big rock on the east islet (I-9, J-9), steep all round; the game map draws it as a closed loop"),
([333.5,273,340.5,279.5],[10,80],"top of the tall rock at K-9"),
([170.5,256,176,261],[10,80],"top of the pillar at E-8")]]
ops+=[{"op":"notfloor","box":b,"h":h,"why":w} for b,h,w in [
([183.2,279.8,185.6,281.3],[0.3,3.7],"end of a plank way buried inside the rock stump 0:141 (F-9)"),
([198.4,231.1,201.0,232.7],[0.3,3.4],"end of a plank way buried inside the rock stump 0:981 (F-7)"),
([345.9,259.1,347.4,260.9],[0.1,4.8],"islet ground buried inside solid rock 0:1242 (join00, the mound under the stairs at K-8)")]]
arch={"source":"main","box":[211.0,284.8,216.2,291.2],"h":[7.5,10.5]}
t={"format":"remapster-trim/2","trims":[
{"name":"atoll","why":"the islets, the plank ways between them and the decks of the two wrecks","target":[{"source":"main"}],"exclude":[arch],"ops":ops},
{"name":"arch","why":"the way through the rock arch on the big south-west islet (G-9), under the rock","target":[arch],
 "ops":[{"op":"cut","h":12,"box":[202,283,229,293],"why":"the rock over the arch, cut at the height of its opening; its foot stays as the sides of the way"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)

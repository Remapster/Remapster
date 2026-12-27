import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the citadel as the game map does, with true doorways, and adds the corridors to the exit that the game map leaves out. Every way, passage and gate is open, and the holes and broken stairs are where the data has them. Only one blemish was found, at two wall ends."
d['new']=[{"role":"compose","cell":"G-8/c1","box":[920,970,937,1006],"ids":["wall-52","wall-48","wall-66","wall-67"],"severity":"low","category":"design",
"title":"Two wall ends beside holes are not square at their doorways",
"text":"In drawing.svg wall-52 ends straight at (922,972) and wall-48 at (934,1004), each at the side of a doorway. On the finished map the end of wall-52 is cut at a slant where the outline of the hole wall-66 touches it, and the end of wall-48 is round beside the hole wall-67. The other sides of these doorways are square. Right would be a square end at full width there too (W-10). It is about 1 px and shows only close up. Also in: G-8/d2."}]
json.dump(d,open(p,'w'),indent=1)

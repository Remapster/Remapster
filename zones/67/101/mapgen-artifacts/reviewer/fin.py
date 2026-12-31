import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The arena, the north tunnel with its gate and the three shut tunnels follow the data, and all lines join. The way people walk is open from the north end to the arena, and the shut parts are pale. One blemish of tone before the three shut gates is left, for compose."
d["new"]=[{"role":"compose","cell":"J-10/a3","box":[1206,1284,1250,1322],"ids":["wall-103","floor-1"],"severity":"low","category":"design",
"title":"Blotches of tone on the floor before the three shut gates",
"text":"On the arena side of wall-103 two soft dark spots lie at about (1238,1295) and (1216,1315), with a lighter patch between them right at the gate. The height map shows no step there, so nothing on the ground explains them. It looks as if the darker edge along the natural rim stops at the built gate wall while other shading overlaps at its two ends. Right: the tone runs evenly up to the gate, with no separate spots. Also in: J-8 before wall-102, H-10 before wall-104."}]
json.dump(d,open(p,"w"),indent=1)

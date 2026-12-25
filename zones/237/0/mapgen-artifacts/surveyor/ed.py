import json
t=json.load(open('out/trim.json'));u,g,b=t['trims']
u['target']=[{"source":"main","box":[150,215,259.5,300],"h":[8.5,21.5]},{"source":"main","box":[259.5,215,380,300],"h":[14,21]},{"source":"sub","box":[150,215,380,300],"h":[8.5,21.5]}]
u['ops']=[u['ops'][0],
 {"op":"keep","ids":["0:387","0:389"],"why":"the great cannon on the deck, a landmark the game map draws"}]
for bx,h,w in [([264,219,312,242],[21,23.6],"the tiled roofs of the two northern consulates; their floor is at 16 to 17"),([264,270,312,293],[21,23.6],"the tiled roofs of the southern consulate and the Presidential Aide's Office; their floor is at 16 to 17"),([356.5,221,369,234],[22.3,24],"the roof of the northern Cannonry; its floor is at 18 to 19"),([356.5,278,369,291],[22.3,24],"the roof of the southern Cannonry; its floor is at 18 to 19")]:
  u['ops'].append({"op":"notfloor","box":bx,"h":h,"why":w})
g['ops'].append({"op":"drop","ids":["0:58","0:59","0:40"],"why":"the brick furnace of the hall: its base covers the gallery floor; the upper trim still shows it"})
json.dump(t,open('out/trim.json','w'),indent=1)

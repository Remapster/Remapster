import json
W=[124,191,222,266]
hi=[({"source":"main","box":W,"h":[8.5,20]}),
 {"source":"sub","box":[108,180,150,285],"h":[8.5,15]},
 {"source":"sub","box":[150,232,194,285],"h":[8.5,15]},
 {"source":"sub","box":[190,180,236,224],"h":[12.5,17]},
 {"source":"main","box":[396,214,418,262],"h":[5,14]},
 {"source":"sub","box":[404,210,432,271],"h":[6.4,11]},
 {"source":"main","box":[358,214,365,249],"h":[2.5,9]},
 {"source":"sub","box":[341,217,361,247],"h":[2.5,7]},
 {"source":"main","box":[354,176,372,192],"h":[5,8]},
 {"source":"sa329","h":[5,10]}]
ex=[{"source":"main","box":b,"h":[8.5,20]} for b in ([124,191,141,224],[124,238,152,264],[166,236,205,266],[189.6,194,222,226])]+hi[1:]
nf=[([131.5,243.8,138.4,250.8],[11.5,15.5],"west of the Tanners' Guild door"),
 ([139.6,252,148,260],[11.5,15.5],"east of the Tanners' Guild door"),
 ([126,214,130,221],[11.5,15.5],"over the door of house 341"),
 ([168,249,180,254.2],[11.5,16],"over the door of house 333"),
 ([170,260,175.2,263.4],[11.5,15.5],"over the door of house 330"),
 ([185,260,192,263.4],[11.5,15.5],"over the door of house 336"),
 ([191.8,196.4,199,200.4],[15.5,19.5],"over the door of house 338"),
 ([207.5,201.5,214,208.5],[15.5,19.5],"over the door of house 342"),
 ([215.5,215.8,219.8,222.6],[15.5,19.5],"over the door of house 343"),
 ([410.8,235,414.2,242],[9.7,13.4],"over the door of house 339"),
 ([404.3,223,410.5,229.3],[9.7,13.4],"over the door of house 340"),
 ([358.2,219,363.6,229.8],[5.7,10.2],"over the door of house 331"),
 ([358.2,238.2,363.6,245],[5.7,10.2],"over the door of house 332")]
sc={"op":"drop","box":[230,0,345,160],"h":[-30,120],"why":"the far view of the castle north of the gate: nobody walks there and the game's map does not draw it"}
nfo=[{"op":"notfloor","box":b,"h":h,"why":"the top of the canopy "+w+", over the balcony"} for b,h,w in nf]
t={"format":"remapster-trim/1","layers":[
 {"name":"street","why":"the streets, squares and passages, and the ground storeys of the rooms",
  "target":[{"source":"main","level":0},{"source":"sub","level":0}],"exclude":ex,
  "ops":[{"op":"cut","above":2.5,"why":"roofs, balconies, tree crowns and upper storeys over the streets and rooms"},sc]+nfo+[
 {"op":"drop","ids":["0:1119","327:116"],"box":[130.5,257,138,266],"h":[8,14.5],"why":"the last piece of the upper Tanners' Guild room's floor, over the stair of the lower room"},
 {"op":"drop","ids":["0:56","329:59","0:245","0:1112"],"box":[363,173.5,371.5,184],"h":[4.4,14],"why":"the last pieces of the tavern's upper floor, over its ground storey"}]},
 {"name":"upper","why":"the balconies and bridges over the streets, and the upper storeys of the rooms",
  "target":[{"source":"main","level":1},{"source":"sub","level":1},*hi],
  "ops":[{"op":"cut","above":2.5,"why":"roofs and canopies over the balconies and upper storeys, and the tree crowns"},sc]}]}
json.dump(t,open("out/trim.json","w"),indent=1)

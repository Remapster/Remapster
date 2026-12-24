import json
sh=["shp_center_h","shp_prt1_h","shp_prt2_h","shp_prt3_h"]
aw=["shp_cen_sun_h","shp_cen_sun2_h","shp_cen_sun3_h","shp_cen_sun4_h","shp_com_jya1","shp_com_jya2","shp_com_flag_h","shp_com_flag2_h","shp_com_flag3_h","shp_com_flag4_h","shp_com_sup_h","_bas_kusa01_h","_bas_kusa02_h","_bas_kusa03_h"]
nf=[{"op":"notfloor","names":sh,"why":"the ledges and roof edges of the shop fronts, 3 to 4 yalms over the street"},
   {"op":"notfloor","names":aw,"why":"awnings, signs and planters on the shop fronts"},
   {"op":"notfloor","names":["tent_b_h"],"why":"canopy tops of the two carts south of the canal"},
   {"op":"notfloor","ids":["0:533","0:534","0:535"],"h":[20.5,23],"why":"the roof edges of the three round shops, over their upper rooms"}]
marks=["main_tower","main_tower_w","big_pipe","big_pipe2","sidetower","sidetower_p","mini_tower","con_roof_big","con_roof_min"]
marks+=["cntd_x08z10","cntd_x08z11","cntd_x09z10","cntd_x09z11","cntd_x07z10","b_wborn_h"]
cl=[f"mntd_{a}" for a in ("x00z04","x00z05","x00z06","x01z02","x01z04","x01z06","x01z07","x02z02","x02z03","x02z07","x02z08","x03z02")]
trims=[
 {"name":"street","why":"the streets, squares and bridges, and every shop at street level",
  "target":[{"source":"main","h":[-5,15.7]},{"source":"sub","h":[2,15.3]}],
  "ops":nf+[
   {"op":"cut","above":3,"why":"roofs, shop ceilings and the upper shops over the street"},
   {"op":"cut","h":7.0,"box":[287,255,376,321],"why":"roof ends of the four shops with floor at 4.8 yalms, over floor nobody walks"},
   {"op":"cut","h":9.0,"box":[381,253,412,284],"why":"roof ends of the shop in the north-east, floor at 6.9 yalms"},
   {"op":"drop","names":aw[:4]+["tent_b_h"],"why":"shop awnings and cart canopies: the cut leaves them in pieces over the street"},
   {"op":"keep","names":["tent_bin_h"],"why":"the two carts, which the game map draws, whole under their canopies"},
   {"op":"keep","names":marks,"why":"the factory building, its chimneys, tanks, furnace yard and water pipes, which the game map draws; no floor under them"},
   {"op":"keep","names":cl,"why":"the cliffs round the harbour, the edge of the water on the game map; no floor under them"}]},
 {"name":"upper-shops","why":"the upper rooms of the three round shops and their terraces, over the street-level shops",
  "target":[{"source":s,"h":[15.8,17.6]} for s in ("sa285","sa286","sa287")]+[{"source":"main","box":[155,305,204,354],"h":[15.7,17.6]}],
  "ops":[{"op":"cut","above":3,"why":"the round roofs over the upper rooms"},
         {"op":"drop","names":["shop_sun2"],"why":"the awnings over the terraces"}]}]
json.dump({"format":"remapster-trim/2","trims":trims},open("out/trim.json","w"),indent=1)

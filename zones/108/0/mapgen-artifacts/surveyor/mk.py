import json
trees=["con_w01_h","con_w02_h","_con_w03_h","_con_w04_h","_con_w05_h","_con_w06_h","con_w07_h","con_w08_h","_con_w09_h"]
crag=["zil_iwa_1_m","zil_iwa_coa1_m","zil_iwa_cob1b_m","zil_iwa_cob1_m","zil_iwa_sta1_m","zil_iwa_sta2_m","zil_iwa_stb1b_m","zil_iwa_stb1_m","zil_iwa_stb2b_m","zil_iwa_stb2_m","zil_iwa_stb3b_m","zil_iwa_stb3_m","zil_iwa_top_m"]
T=lambda:{"op":"drop","names":trees,"why":"trees: their crowns hide the ground people walk on"}
json.dump({"format":"remapster-trim/2","trims":[
 {"name":"field","why":"the whole highlands: open ground, one level, with the Crag of Dem standing as the game map draws it",
  "target":[{"source":"main","level":0}],
  "exclude":[{"box":[282,202,318,238],"h":[-25,-18]}],"ops":[T()]},
 {"name":"covered","why":"the ground that lies under something: under the rim of the Crag of Dem, under the crystal ridge north-east of it, and in three cave mouths in the cliffs",
  "target":[{"source":"main","level":0,"box":[280,200,332,240]},{"source":"main","level":0,"box":[357,162,378,193]},{"source":"main","level":0,"box":[112,240,120,245]},{"source":"main","level":0,"box":[232,208,237,216]},{"source":"main","level":0,"box":[392,219,400,224]}],
  "tracing":{"city_shortest_line_yalm":8},
  "ops":[T(),
   {"op":"drop","names":crag,"box":[279,199,332,241],"h":[-21,130],"why":"the dome, rim and corner towers of the crag, over the ground people walk under; the feet and the three small stair towers stay"},
   {"op":"drop","names":["cry_line02_h","cry_line03_h"],"box":[357,162,378,193],"h":[-38,-15],"why":"the upper part of the crystal ridge, over the ground people walk under"},
   {"op":"drop","ids":["0:607","0:865"],"box":[111,239,121,246],"h":[-0.85,60],"why":"the rock over the cave mouth at the west end"},
   {"op":"drop","ids":["0:275","0:864"],"box":[231,207,238,217],"h":[-8.85,60],"why":"the rock over the cave mouth in the central hill, G-7"},
   {"op":"drop","ids":["0:609","0:866","0:989"],"box":[391,218,401,225],"h":[-16.6,60],"why":"the rock over the way to Gusgen Mines"}]}]},open("out/trim.json","w"),indent=1)

import json
DROP=["_wi_*","_win_*","wi_[!dih]*","wi_d_*","wi_h_*","wi_ha_fl[!71]*","wi_ha_fl1","wi_ha_fl1[!5]*"]
tun=[237.0,96.0,261.8,124.6]; tunh=[-0.6,3.0]
br=[196.0,221.5,206.5,231.5]; brh=[4.0,9.3]
shell=["0:200","0:201","0:202","0:203","0:204","0:205","0:704","0:1324"]
hill={"source":"main","box":[74.0,385.0,416.0,512.0]}
t={"format":"remapster-trim/1","layers":[
 {"name":"street","why":"the islands and their paths, the plank bridges, the ring round Heavens Tower and the manors from outside, with the stairs to their roof terraces",
  "target":[{"source":"main","level":0},{"source":"main","level":1}],
  "exclude":[{"source":"main","level":0,"box":tun,"h":tunh},{"source":"main","level":0,"box":br,"h":brh}],
  "ops":[
   {"op":"cut","above":3,"why":"the great tree's crown over Heavens Tower and the forest's leaves over the banks and roads"},
   {"op":"keep","ids":shell,"why":"the five manors and the Consulate of Jeuno from outside: the game's map draws them, and their terraces are floor. Their rooms are on the layer under"},
   {"op":"keep","names":["wi_z_jmp0?","wi_my0?"],"ids":["0:58","0:69","0:70","0:75","0:76","0:77","0:125","0:128"],"why":"ground that rises more than 3 yalms over the nearest floor: the banks and forest floor in the south, the hillock at (250, 403), the stump at (239, 272)"},
   {"op":"drop","ids":["0:814","0:815","0:816","0:817","0:818","0:819","0:820","0:821","0:822","0:938","0:940","0:941","0:1010","0:1011","0:1012","0:839","0:289","0:430","0:481","0:483","0:488","0:813","0:823","0:824","0:837","0:840","0:908","0:910","0:939"],"why":"trees behind the residential gate, standing on nothing: only slices of them were left"},
   {"op":"notfloor","box":[166.9,392.6,171.7,396.2],"h":[9.47,11.47],"why":"the top of a boulder in the forest, no way over the ground"},
   {"op":"notfloor","box":[166.2,187.3,171.8,189.6],"h":[12.07,14.27],"why":"the top of a grassy boulder on the slope, no way over the ground"}]},
 {"name":"under","why":"what lies under the street layer: the rooms of the manors and the consulate, the passage to Toraimarai Canal under the hill, the ground under the west end of the tower bridge",
  "target":[{"source":"sub"},{"source":"main","level":0,"box":tun,"h":tunh},{"source":"main","level":0,"box":br,"h":brh}],
  "ops":[{"op":"drop","names":DROP,"why":"everything outdoors, which the street layer shows: here only the rooms, the passage and the ground tiles under the bridge stay"},
   {"op":"cut","above":3,"why":"ceilings, roof terraces and turrets over the rooms, the hill over the passage, the bridge over the ground"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

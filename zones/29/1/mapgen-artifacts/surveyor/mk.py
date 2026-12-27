import json
W=[298,298,314,312];E=[336,312,350,326]
main=[216,230,400,325]
t={"format":"remapster-trim/2","trims":[
{"name":"islands","why":"the main island and the small islands, open to the sky; trees over the floor taken away",
 "target":[{"source":"main"}],
 "exclude":[{"source":"main","box":[303.9,300.5,310.6,309.6]},{"source":"main","box":[338.3,314.6,344.1,323.4]}],
 "ops":[
 {"op":"notfloor","box":main,"h":[-8.1,-7.8],"why":"a flat invisible sheet at -7.95 under and beside the main island: no ground is drawn at that height, and part of it hangs in the open air"},
 {"op":"notfloor","names":["_tu_w01_h"],"why":"floor on the trunks and crowns of trees, 5 to 10 yalms over the ground"},
 {"op":"drop","names":["_tu_w01_h","_tab_w051_lw_h","_rat_w05p_h","_rat_w05_h","_rat_w04_h","_tab_w01_md_5p","_tab_w01_nr","_tab_w01l_h"],"box":main,"h":[-20,60],"why":"trees and bushes over the floor of the main island and its two gullies; the game map draws none"}]},
{"name":"caves","why":"the two short caves under the southern high ground",
 "target":[{"source":"main","box":[303.9,300.5,310.6,309.6]},{"source":"main","box":[338.3,314.6,344.1,323.4]},{"source":"main","box":[301.7,306.5,303.9,309.3],"h":[-1,3.9]},{"source":"main","box":[344.1,314.5,346.3,317.3],"h":[-1,3.9]}],
 "ops":[{"op":"cut","h":4,"why":"the high ground, its trees and the cave roofs over the two caves"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

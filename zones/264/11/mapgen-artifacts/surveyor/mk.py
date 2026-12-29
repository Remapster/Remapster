import json,sys
names=["yok_tree00","yok_stb_tre2","yok_stb_tre4","yok_stb_tre5","yok_ne01","yok_ne02","yok_ne03","_yok_rof03","_yok_poi2","yok_kirikabu01","yok_touboku00"]
nf={"op":"notfloor","names":names,"why":"upper sides of trunks, roots, stumps, fallen logs, crowns and giant plants: things standing on the ground, no way"}
dr={"op":"drop","names":names,"why":"the same trunks, roots, stumps, logs and crowns, which hide the ground beside and under them"}
rof=["_yok_rof01","_yok_rof03","_yok_rof_st00","_yok_rof_st01","_yok_rof_st02","_yok_rof_st05","_yok_rof_coo1","_yok_rof_coi01","_yok_tr_leaf1"]
cd={"op":"drop","names":rof,"why":"the canopy shell over and round the whole map, whose rim hangs down past the floor"}
cn={"op":"notfloor","names":rof,"why":"upper side of the canopy shell, 7 to 36 yalms high at the rim"}
top={"op":"notfloor","box":[301,256,315,268],"h":[18,60],"why":"upper side of the root arch over the east hollow, 20 to 32 yalms high; the hollow's floor under it stays"}
pl={"op":"drop","names":["_yok_sida8","yok_ki_ana","yok_tree02"],"why":"giant ferns, a hollow stump and a small tree that hide the ground they stand on"}
hollow=[303,257,314,267.5]
slab={"op":"drop","names":["yok_touboku02"],"why":"a fallen trunk lying outside the floor of this map, at 278,308"}
t={"format":"remapster-trim/2","trims":[
 {"name":"ways","why":"the sunken ways and clearings between the banks, up to 3 yalms high, and the root hollow at the east end",
  "target":[{"source":"main","level":0,"h":[-6,3]},{"source":"main","level":0,"box":hollow,"h":[-2,9]}],
  "ops":[{"op":"cut","above":3,"why":"crowns, root arches and overhanging banks over the ways"},nf,cn,top,dr,cd,slab]},
 {"name":"banks","why":"the grassy bank tops, 3 to 11 yalms high, which the data joins to the ways by ramps such as the one at 240,277",
  "target":[{"source":"main","level":0}],
  "ops":[{"op":"cut","above":3,"why":"crowns and root arches over the bank tops"},dr,cd,pl,slab]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

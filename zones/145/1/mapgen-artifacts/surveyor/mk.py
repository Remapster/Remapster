import json
drop={"op":"drop","names":["gid_w0[12]_h"],"why":"palm trees: their crowns hide the floor of the camps"}
cut={"op":"cut","above":3,"why":"tunnel ceilings, and the upper part of the tower huts in the camps, which hangs over floor people walk on; the foot of each hut stays"}
can=["gd_rob_*","gd_tua_*","gd_tuab_*","gd_roatua_*","gd_robtua_coi[34]","gd_robtua_st[34]"]
def keep(n,w): return {"op":"keep","names":n,"why":w}
w="the canyon's own ground and cliffs, open to the sky; the pieces over the tunnel mouths (gd_robtua_coi2, st1, st2) are left to the cut"
t={"format":"remapster-trim/2","trims":[
 {"name":"ground","why":"the whole map: canyon ways, camps, tunnels and the stone bridge","target":[{"source":"main"}],
  "ops":[drop,cut,keep(can,w),keep(["gd_p_hasi"],"the stone bridge at G-10, which people walk over")]},
 {"name":"under-bridge","why":"the floor that runs on under the two ends of the stone bridge at G-10","target":[{"source":"main","level":0,"box":[207,318,218,323],"h":[-2,1]}],
  "ops":[drop,cut,keep(can,w),{"op":"drop","names":["gd_p_hasi"],"why":"the stone bridge, shown in ground: its deck hides the floor below"}]}]}
json.dump(t,open("out/trim.json","w"),indent=1)

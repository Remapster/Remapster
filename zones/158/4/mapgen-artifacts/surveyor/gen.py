import json,sys
above=float(sys.argv[1])
Q=[("SW",[240,256,256,272]),("NW",[240,240,256,256]),("NE",[256,240,272,256]),("SE",[256,256,272,272])]
segs=[174,173,175,176]+list(range(177,189))
names=["lowest","second","third","top"]
tr=[]
for t in range(4):
    lo=48+16*t
    own=segs[4*t:4*t+4]; up=segs[4*t+4:]; dn=segs[:4*t]
    ops=[]
    other=["0:%d"%i for i in dn+up]
    ops.append({"op":"drop","ids":other,"why":"the other turns of the ramp, which stand exactly over and under this one, each with its tower wall"})
    ops.append({"op":"cut","above":above,"why":"the tower wall, which leans in over the outer edge of the ramp"})
    tr.append({"name":"turn%d"%(t+1),"why":f"the {names[t]} turn of the spiral ramp, clockwise up from {lo} to {lo+16} yalm",
      "target":[{"source":"main","box":b,"h":[lo+4*q-1.5,lo+4*q+12]} for q,(_,b) in enumerate(Q)],"ops":ops})
json.dump({"format":"remapster-trim/2","trims":tr},open("out/trim.json","w"),indent=1)

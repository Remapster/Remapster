import json,sys
ab=float(sys.argv[1]) if len(sys.argv)>1 else 3
Q=[("NE",[256,236,276,256]),("SE",[256,256,276,276]),("SW",[236,256,256,276]),("NW",[236,236,256,256])]
T=[]
for k in range(1,10):
    b=-8+16*(k-2); t=[]
    for i,(n,box) in enumerate(Q):
        lo=b-1+4*i; hi=lo+15
        if k==1: lo=-20
        if k==9: hi=min(hi,122)
        t.append({"source":"main","box":box,"h":[lo,hi]})
    T.append({"name":f"turn-{k}","why":f"turn {k} of 9 of the spiral ramp, counted from the foot, from north clockwise to north; each turn lies 16 yalm over the one before","target":t,
     "ops":[{"op":"cut","above":ab,"why":"the next turn of the ramp and all that lies over it"}]})
T.append({"name":"top","why":"the flat floor with the lift, over the whole ramp","target":[{"source":"main","h":[142,150]}],"ops":[{"op":"cut","above":3,"why":"the rock wall that leans in over the edge of the floor"}]})
W="bulges of the rock wall that encloses the ramp, 2 to 7 yalm over it: a wall face nobody can climb to"
S=[("north",[250,240,263.5,243.1],-15),("north-east",[264.8,241,271,246.6],-9),("east",[268.7,249,271.5,263],-9),("south-east",[265,265.4,271,271],-13),
   ("south",[248.5,268.6,262,271],-15.2),("south-west",[241,265.4,247.2,271],-14),("west",[240.5,249,243.4,263],-12),("north-west",[241,241,247.2,246.6],-10)]
N=[{"op":"notfloor","box":b,"h":[lo,122],"why":n+" side: "+W} for n,b,lo in S]
T[0]["ops"]+=N
json.dump({"format":"remapster-trim/2","trims":T},open('out/trim.json','w'),indent=1)

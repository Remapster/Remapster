import json,sys
U=float(sys.argv[4]) if len(sys.argv)>4 else 6.3
A=float(sys.argv[1]) if len(sys.argv)>1 else 3
B=float(sys.argv[2]) if len(sys.argv)>2 else 2
Q=[([256,240,271.5,256],0),([256,256,271.5,271.5],4),([240,256,256,271.5],8),([240,240,256,256],12)]
def lo(k,o): return 16*k-24+o-1.0
T=[{"name":"base","why":"the hall, its corridors, the round chamber at the foot of the tower and the first way up along its wall",
 "target":[{"source":"main","box":[271.5,200,405,300]}]+[{"source":"main","box":b,"h":[-25,round(lo(0,o)+1+U,2) if o else -15.5]} for b,o in Q],
 "ops":[{"op":"cut","above":B,"why":"the roofs of the hall and corridors with the bulging tops of their walls, and the turns of the spiral way over the chamber"}]}]
for k in range(1,9):
    T.append({"name":f"turn{k}","why":f"turn {k} of 8 of the spiral way up the tower, from {16*k-24} yalms in the north-east, clockwise"+(" to its top end at 113 yalms" if k==8 else f" to {16*k-8}"),
     "target":[{"source":"main","box":b,"h":[round(lo(k,o)+.01,2),round(lo(k,o)+1+U,2)]} for b,o in Q],
     "ops":[{"op":"cut","above":A,"why":"the turns of the spiral way above this one"}]})
json.dump({"format":"remapster-trim/2","trims":T},open(sys.argv[3] if len(sys.argv)>3 else 'out/trim.json','w'),indent=1)

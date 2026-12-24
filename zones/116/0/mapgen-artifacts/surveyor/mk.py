import json
T=[("north tower (Outer Horutoto Ruins, H-3)",[240.8,104.05,247.2,111.6],37.25,[243.2,100.2,244.8,107.9]),
   ("east tower (Inner Horutoto Ruins, J-7)",[328.4,232.8,335.95,239.2],13.25,[332.1,235.2,339.8,236.8]),
   ("south tower (Outer Horutoto Ruins, J-11)",[304.8,344.4,311.2,351.95],17.25,[307.2,348.1,308.8,355.8])]
trees={"op":"drop","names":["_sal_w01_h","_sal_w02_h","_sal_w03_h","_sal_w04_h","_sal_w05_h","_win_w04l"],"why":"trees, palms and grass over the field, and the treetops over the gate tunnel to Windurst"}
nf=[{"op":"notfloor","box":b,"h":[round(h+.6,2),round(h+6,2)],"why":"buttresses of the "+n+" and the housing of its stairs: stone one could stand on, no floor"} for n,b,h,s in T]
op=[{"op":"cut","h":round(h+1.25,2),"box":b,"why":"the "+n+" above its foot: the room inside, its doorway and the top of its stairs are floor at field height"} for n,b,h,s in T]
C=[(244,108,0,-1),(332,236,1,0),(308,348,0,1)]
st=[]
for (n,b,h,_),(x,y,dx,dy) in zip(T,C):
  for d0,d1,k,w in [(2.7,8.2,-5.75,"the ground and the ceiling over the lower stairs of the "),(1.4,2.7,-2.75,"the ceiling over the upper stairs of the ")]:
    p=sorted([x+dx*d0-abs(dy)*1.2,x+dx*d1+abs(dy)*1.2]);q=sorted([y+dy*d0-abs(dx)*1.2,y+dy*d1+abs(dx)*1.2])
    st.append({"op":"cut","h":round(h+k,2),"box":[round(v,2) for v in (p[0],q[0],p[1],q[1])],"why":w+n})
gate={"op":"cut","above":3,"box":[222,358.9,232,362.9],"why":"vault of the gate tunnel to Windurst Woods, over the way people walk"}
t={"format":"remapster-trim/2","trims":[
 {"name":"field","why":"the open land with its bridges, the rooms in the three towers and the gate tunnel to Windurst; the ground over the tower stairs stays",
  "target":[{"source":"main"}],"exclude":[{"source":"main","level":0,"box":s,"h":[round(h-12,2),round(h-.3,2)]} for n,b,h,s in T],"ops":[trees]+nf+op+[gate]},
 {"name":"stairs","why":"the stairways from the three tower rooms down to the Horutoto Ruins, which run under the field",
  "target":[{"source":"main","level":0,"box":s,"h":[round(h-12,2),round(h-.3,2)]} for n,b,h,s in T],
  "ops":[trees]+op+st}]}
s=json.dumps(t,indent=1)
open("out/trim.json","w").write(s)

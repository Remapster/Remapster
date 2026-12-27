import json,copy
R=lambda b:[round(x,1) for x in b]
def cut(h,why,box=None):
    o={"op":"cut","h":h}
    if box: o["box"]=R(box)
    o["why"]=why; return o
ops=[cut(-27,"rock roof over the highest ways, floor -30; it holds for the whole map, the boxes below cut deeper")]
for b,w in [([279,176,330,208],"north-east cave"),([295,208,330,240],"way south from the north-east cave"),([263,228,295,240],"north end of the east chamber and the way to it"),
 ([180,240,215,272],"west end of the west chamber and the way south of it"),([231,240,247,272],"ways east of the west chamber"),([247,256,330,272],"ways south of the east chamber"),
 ([231,272,330,288],"ways of the middle south"),([180,288,330,330],"the south and the south-west cave")]:
    ops.append(cut(-37,"rock roof, floor -40: "+w,b))
for b,w in [([279,272,330,288],"way to the south-east cave"),([247,288,330,330],"south-east cave and the ways to it")]:
    ops.append(cut(-47,"rock roof, floor -50: "+w,b))
# crossings
st=[[247,245,251.5,256],[247,248.2,253.3,256],[247,250.2,258,256]]
def r(b,du=0): return [b[0+1]-25+du,535-b[2],b[3]-25+du,535-b[0]]
for b in st: ops.append(cut(-37,"rock roof over the lower bend (floor -40) at the crossing 254,248; the upper bend beside it is at -30",b))
for b in st: ops.append(cut(-37,"rock roof over the lower bend (floor -40) at the crossing 223,280; the upper bend beside it is at -30",r(b)))
for b in st: ops.append(cut(-47,"rock roof over the lower bend (floor -50) at the crossing 271,280; the upper bend beside it is at -40",r(b,48)))
# ramps
s=[(-29.5,[282.5,208,292,219]),(-33,[285,208,292,219]),(-37,[283,208,292,211.5])]
for n,f in [("285,213",lambda b:b),("209,277",lambda b:[494-b[2],b[1]+64,494-b[0],b[3]+64]),("301,251",lambda b:[b[0]+16,464-b[3],b[2]+16,464-b[1]])]:
    for h,b in s: ops.append(cut(h,f"rock roof over the ramp from -30 to -40 at {n}, in steps down the slope",f(b)))
for h,b in [(-39.8,[236,306,247,315]),(-42,[236,308,247,315]),(-45,[244,308,247,315])]:
    ops.append(cut(h,"rock roof over the ramp from -40 to -50 at 240,309, in steps down the slope",b))
ch=[([215,247,231,265],"west chamber"),([270,240,288,256],"east chamber")]
o1=ops+[cut(-29,f"rock vault over the {w}: ledges and bridge at -31 to -33 stay",b) for b,w in ch]
o2=ops+[cut(-37,f"vault, ledges and bridge of the {w}, to show the floor (-40) under the bridge",b) for b,w in ch]
T=[{"name":"tunnels","why":"all caves, tunnels and ramps, with the bridges over the two chambers","target":[{"source":"main"}],"ops":o1},
   {"name":"under-bridges","why":"the same with the two bridges and their ledges removed: the chamber floors that run through under them","target":[{"source":"main"}],"ops":o2}]
json.dump({"format":"remapster-trim/2","trims":T},open('out/trim.json','w'),indent=1)

import json,sys,copy
R=lambda b:[round(x,1) for x in b]
def cut(h,why,box=None):
    o={"op":"cut","h":round(h,2)}
    if box: o["box"]=R(box)
    o["why"]=why; return o
def build(tun=0.0,cave=0.0,ch=-28.5):
    ops=[cut(-22+cave,"rock roof of the north-west cave, floor -30; it holds for the whole map, the boxes below cut deeper")]
    N="roof of the narrow ways, floor -30: "
    for b,w in [([247,180,330,256],"north and east"),([215,232,247,284],"at the west chamber"),([239,222,247,240],"south-east of the north-west cave"),([237,190,247,208],"north-east of the north-west cave")]: ops.append(cut(-26.5+tun,N+w,b))
    C="roof of the wide caves, floor -40: "
    for b,w in [([279,176,330,240],"north-east cave"),([263,228,295,240],"north end of the east chamber"),([180,240,215,272],"west end of the west chamber"),([231,240,238,272],"east end of the west chamber"),([247,256,330,272],"south end of the east chamber"),([180,288,263,330],"south-west cave")]: ops.append(cut(-32+cave,C+w,b))
    T="roof of the narrow ways, floor -40: "
    for b,w in [([279,192,288,208],"west of the north-east cave"),([295,216,330,240],"south of the north-east cave"),([286,228,295,240],"north-east of the east chamber"),([180,262,215,272],"south-west of the west chamber"),([238,240,247,272],"east of the west chamber"),([247,256,272,272],"middle"),([272,263,286,272],"south of the east chamber"),([286,256,330,272],"east end"),([231,272,330,288],"middle south"),([205,288,247,304],"north-east of the south-west cave")]: ops.append(cut(-36.5+tun,T+w,b))
    for b in [[279,272,330,330],[263,288,330,330]]: ops.append(cut(-42+cave,"roof of the south-east cave, floor -50",b))
    for b,w in [([279,272,289,285],"north of the south-east cave"),([263,284,274,300],"west of the south-east cave"),([263,304,272,330],"south-west of the south-east cave"),([247,288,263,330],"round the southern warp")]: ops.append(cut(-46.5+tun,"roof of the narrow ways, floor -50: "+w,b))
    st=[[247,245,251.5,256],[247,248.2,253.3,256],[247,250.2,258,256]]
    r=lambda b,du=0:[b[1]-25+du,535-b[2],b[3]-25+du,535-b[0]]
    for f,h,w in [(lambda b:b,-37,"254,248"),(r,-37,"223,280"),(lambda b:r(b,48),-47,"271,280")]:
        for b in st: ops.append(cut(h,f"roof over the lower bend at the crossing {w}; the upper bend beside it is 10 yalm higher",f(b)))
    s=[(-28.8,[282.5,208,292,219]),(-32,[285,208,292,216.5]),(-33.5,[282.5,208,286,213.5]),(-36.5,[282.5,208,292,211.5])]
    for n,f in [("285,213",lambda b:b),("209,277",lambda b:[494-b[2],b[1]+64,494-b[0],b[3]+64]),("301,251",lambda b:[b[0]+16,464-b[3],b[2]+16,464-b[1]])]:
        for h,b in s: ops.append(cut(h,f"roof over the ramp from -30 to -40 at {n}, in steps down the slope",f(b)))
    for h,b in [(-36.5,[236,304,247,306]),(-39.3,[236,306,247,315]),(-41.7,[237.5,308,247,315]),(-44.7,[244,308,247,315])]: ops.append(cut(h,"roof over the ramp from -40 to -50 at 240,309, in steps down the slope",b))
    W=[([215,243,231,269],"west chamber"),([266,240,292,256],"east chamber")]
    U=[([215,243,231,269],"west chamber"),([270,240,288,256],"east chamber")]
    U=[([215,247,231,265],"west chamber"),([270,240,288,256],"east chamber")]
    a=[cut(ch,f"vault over the {w}: ledges and bridge at -31 to -33 stay",b) for b,w in W]
    u=[cut(-37,f"vault, ledges and bridge of the {w}, to show the floor (-40) under the bridge",b) for b,w in U]
    M=[{"source":"main"}]
    ex=[{"source":"main","box":b,"h":[-36.9,-15]} for b,_ in U]
    return {"format":"remapster-trim/2","trims":[{"name":"tunnels","why":"all caves, tunnels and ramps from above, with the bridges over the two chambers","target":M,"ops":ops+a},
     {"name":"under-bridges","why":"the same with the two bridges and their ledges removed: the chamber floors that run through under them","target":M,"exclude":ex,"ops":ops+a+u}]}

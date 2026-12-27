import subprocess
def add(a,x): 
    r=subprocess.run(["./mgpy","svgq.py","add",a,x],capture_output=True,text=True); 
    if r.returncode: print(a,r.stdout,r.stderr)
def flight(area,id,horiz,start,a,b,n=10,at=None):
    ps=at or [start+5*i for i in range(n)]
    d=" ".join(f"M{a},{p} L{b},{p}" if horiz else f"M{p},{a} L{p},{b}" for p in ps)
    add(area,f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
W="west-corridors"
flight(W,"stairs-coast-upper",True,838,627,653)
flight(W,"stairs-coast-lower",False,653,883,909)
flight(W,"stairs-hall-north-upper",False,966,883,909)
flight(W,"stairs-hall-north-lower",True,909,1011,1037)
flight(W,"stairs-hall-west-upper",False,838,1011,1037)
flight(W,"stairs-hall-west-lower",True,1037,883,909)
flight("shaft-chamber","steps-shaft",False,0,1139,1165,at=[787,791,796,800])
stones=[ # north heap, back to front
 [(892,750),(901,748),(905,753),(902,760),(893,759)],
 [(886,762),(892,757),(897,763),(896,772),(890,778),(886,774)],
 [(899,763),(906,759),(906,776),(901,780),(897,772)],
 [(888,782),(892,779),(895,782),(892,785)],
]
maps={"north":(W,lambda x,y:(x,y)),"northeast":("maze-halls",lambda x,y:(x+256,y+128)),
      "southeast":("maze-halls",lambda x,y:(2048-(x-0)+0,0))}
maps["southeast"]=("maze-halls",lambda x,y:(2304-(x+256),2176-(y+128)))
for k,(area,f) in maps.items():
    for i,s in enumerate(stones,1):
        d="M"+" L".join("%d,%d"%f(*p) for p in s)+" Z"
        add(area,f'<path id="rubble-{k}-{i}" data-layer="decorations" class="rm-f-rock rm-s-decoration" d="{d}"/>')

import subprocess,sys,json
def q(*a):
    r=subprocess.run(["./mgpy","svgq.py",*a],capture_output=True,text=True); print((r.stdout+r.stderr).strip())
    if r.returncode: sys.exit(1)
ids=[[],[]]
for g,n,x,y in [("northwest-hall","northwest",896,1024),("northeast-hall","northeast",1152,1024),("central-chambers","centre",1024,1280),("southwest-hall","southwest",960,1408),("southeast-hall","southeast",1088,1408)]:
    q("rm","teleporter-"+n); i="teleporter-"+n; c='data-layer="landmarks" class="rm-f-paper rm-s-building"'
    q("add",g,f'<rect id="{i}.base" {c} x="{x-10}" y="{y-10}" width="20" height="20"/><circle id="{i}.disc" {c} cx="{x}" cy="{y}" r="6"/>')
    ids[0]+=[i+".base",i+".disc"]
P=[("M",-30,-23),("A",-23,-30),("L",-14,-30),("A",-9,-18),("L",-18,-9),("A",-30,-14)]
for g,cx,cy in [("northwest-hall",896,896),("northeast-hall",1152,896),("southwest-hall",896,1280),("southeast-hall",1152,1280)]:
    c='data-layer="decorations" class="rm-f-paper rm-s-decoration"'; s=""
    for n,sx,sy in [("nw",1,1),("ne",-1,1),("sw",1,-1),("se",-1,-1)]:
        sw=1 if sx*sy>0 else 0
        d=" ".join((f"A7,7 0 0 {sw} " if k=="A" else k)+f"{cx+sx*a},{cy+sy*b}" for k,a,b in P)+" Z"
        s+=f'<path id="{g}.plinth.{n}" {c} d="{d}"/>'; ids[1].append(f"{g}.plinth.{n}")
    s+=f'<circle id="{g}.column" {c} cx="{cx}" cy="{cy}" r="5"/>'; ids[1].append(g+".column")
    q("add",g,s)
json.dump(ids,open("scratch/ids.json","w"))

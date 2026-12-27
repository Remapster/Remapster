import subprocess
F=[("entrance-way","h",858,870,range(845,881,5),"way-north"),
("entrance-way","v",922,934,range(903,920,4),"way-east"),
("entrance-way","h",922,934,range(936,953,4),"way-south"),
("north-corridors","v",858,870,range(975,1011,5),"low"),
("north-corridors","h",1050,1062,range(903,920,4),"mid-north"),
("north-corridors","v",922,934,range(1064,1081,4),"mid-east"),
("north-corridors","h",1050,1062,(933,937),"broken")]
for area,d,a,b,ps,n in F:
    xml="".join(f'<path id="stair-{n}-{i}" class="rm-s-stair" data-layer="stairs" d="'+(f'M{a},{p} L{b},{p}' if d=="h" else f'M{p},{a} L{p},{b}')+'"/>' for i,p in enumerate(ps,1))
    r=subprocess.run(["./mgpy","svgq.py","add",area,xml],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-400:])

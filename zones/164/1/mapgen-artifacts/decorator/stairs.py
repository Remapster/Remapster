import subprocess
F=[("exit-way","exit",'v',range(846,882,5),858,870),
("exit-way","corner",'h',range(903,920,4),922,934),
("exit-way","gate",'v',range(936,953,4),922,934),
("north-corridor","north",'h',range(975,1011,5),858,870),
("crossing-corridors","mid-n",'v',range(904,921,4),1050,1062),
("crossing-corridors","mid-s",'v',range(936,953,4),1050,1062),
("crossing-corridors","mid-e",'h',range(1064,1081,4),922,934)]
for area,n,k,r,a,b in F:
    x=''
    for i,p in enumerate(r,1):
        d=f"M{a},{p} L{b},{p}" if k=='v' else f"M{p},{a} L{p},{b}"
        x+=f'<path id="stair-{n}-{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>'
    print(subprocess.run(["./mgpy","svgq.py","add",area,x],capture_output=True,text=True))

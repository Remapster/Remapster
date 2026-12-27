import subprocess,sys
def add(area,xml):
    subprocess.run(["./mgpy","svgq.py","add",area,xml],check=True)
def flight(area,id,ds):
    add(area,f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="{" ".join(ds)}"/>')
v=lambda ys:[f"M1178,{y} L1190,{y}" for y in ys]
h=lambda xs:[f"M{x},1050 L{x},1062" for x in xs]
A="entrance-stairs"
flight(A,"stairs-north-upper",v(range(968,1019,5)))
flight(A,"stairs-north-lower",v(range(1030,1051,5)))
flight(A,"stairs-west-upper",h(range(1153,1178,6)))
flight(A,"stairs-west-middle",h(range(1095,1144,6)))
flight(A,"stairs-west-lower",h(range(1031,1080,6)))
dev={"ring":[("nw",989,989,1,1),("ne",1123,989,-1,1),("sw",989,1123,1,-1),("se",1123,1123,-1,-1)],
"north-chamber":[("north",1056,917,0,1)],"south-chamber":[("south",1056,1195,0,-1)]}
for a,l in dev.items():
    for n,x,y,dx,dy in l:
        add(a,f'<circle id="device-{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="2"/>')
add("round-room",'<circle id="dome" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1248" cy="1056" r="8"/>')
add("round-room",'<circle id="dome-top" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="1248" cy="1056" r="3"/>')

for a,l in dev.items():
    for n,x,y,dx,dy in l:
        if dx: ds=[f"M{x+dx*(k+1)},{y+dy*(k-1)} L{x+dx*(k-1)},{y+dy*(k+1)}" for k in (4,7)]
        else: ds=[f"M{x-2},{y+dy*k} L{x+2},{y+dy*k}" for k in (7,11)]
        flight(a,f"stairs-device-{n}",ds)

import re
# id, group, axis of the climb, start, end, side a, side b (px)
F=[("exit-upper","north-corridors","y",653,689,1178,1190),
("exit-lower","north-corridors","y",711,728,1178,1190),
("gate-east","north-corridors","x",1040,1075,730,742),
("corner-east","north-corridors","x",1160,1177,730,742),
("shaft-upper","north-corridors","y",781,817,1114,1126),
("shaft-lower","north-corridors","y",839,857,1114,1126),
("broken","north-corridors","x",1127,1131,858,870),
("cave-east","north-corridors","y",903,920,1178,1190),
("cave-east-low","north-corridors","x",1159,1177,922,934),
("hall-east","north-chambers","x",1031,1048,794,806),
("hall-cave","north-chambers","y",807,826,1050,1062),
("central-cave","central-chambers","y",1037,1073,1050,1062),
("south-cave","south-chambers","x",1094,1112,1178,1190),
("south-cave-low","south-chambers","y",1158,1177,1114,1126),
("broken-south","south-chambers","y",1238,1242,858,870),
("south-passage","south-chambers","x",871,889,1242,1254)]
out={}
for n,g,ax,a,b,s,t in F:
    k=max(1,round((b-a)/4.5))
    for i in range(k+1):
        p=round(a+(b-a)*i/k,1); p=int(p) if p==int(p) else p
        d=f"M{p},{s} L{p},{t}" if ax=="x" else f"M{s},{p} L{t},{p}"
        out.setdefault(g,[]).append(f'<path id="stair-{n}-{i+1}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
W,H,X,Y=47,16.8,18.5,8.8  # 42 % of the stencil size: the corridors are 12 px wide
out["north-corridors"].append(f'<use id="drop-broken-stairs" data-layer="decorations" href="#rm-one-way" x="{1133-X}" y="{round(864-Y,1)}" width="{W}" height="{H}"/>')
out["south-chambers"].append(f'<use id="drop-broken-stairs-south" data-layer="decorations" href="#rm-one-way" x="{864-X}" y="{round(1235-Y,1)}" width="{W}" height="{H}" transform="rotate(-90 864 1235)"/>')
s=open('out/decor.svg').read()
for g,l in out.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+"\n".join(l)+"\n"+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)

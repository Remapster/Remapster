import subprocess,json
def add(area,x):
    r=subprocess.run(['./mgpy','svgq.py','add',area,x],capture_output=True,text=True)
    if r.returncode: print(x,r.stdout,r.stderr)
P='data-layer="landmarks" class="rm-f-paper rm-s-building"'
S='data-layer="stairs" class="rm-s-stair"'
nw,se='ruin-north-west','ruin-south-east'
add(nw,f'<path id="step-nw" {S} d="M803,718 L877,718 L877,794 L803,794 Z"/>')
for i,(x,y) in enumerate([(814,729),(866,729),(814,783),(866,783)],1):
    add(nw,f'<path id="pillar-nw-{i}" {P} d="M{x},{y-7} L{x+7},{y} L{x},{y+7} L{x-7},{y} Z"/>')
for i,(a,b,c,d) in enumerate([(1178,1094,1270,1186),(1186,1102,1262,1178),(1193,1109,1254,1170)],1):
    add(se,f'<path id="step-se-{i}" {S} d="M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z"/>')
for i,(x,y) in enumerate([(1224,1087),(1171,1140),(1278,1140),(1224,1194)],1):
    add(se,f'<rect id="pillar-se-{i}" {P} x="{x-8}" y="{y-8}" width="16" height="16"/>')
for i,(x,y) in enumerate([(1166,679),(1281,717),(1281,853)],1):
    add('island',f'<rect id="pillar-lone-{i}" {P} x="{x-5}" y="{y-5}" width="10" height="10"/>')
B={2:(31,38,62,41),3:(16,23,32,25)}
for i,(k,x,y,m) in enumerate([(2,996,630,1),(3,968,650,.95),(3,740,706,1.05),(3,1140,700,1),(3,1134,734,.92),(2,1084,762,.95),(3,1053,786,1.05),(3,1306,734,1),(3,1254,872,1.08),(3,768,886,1),(3,803,874,.93),(3,1344,968,.95),(2,1356,1016,1),(3,1130,1078,1),(3,1344,1254,1.05)],1):
    ax,ay,w,h=[round(v*m,1) for v in B[k]]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if i%3==0 else ''
    add('island',f'<use id="shrub-{i}" data-layer="decorations" href="#rm-bush-{k}" x="{round(x-ax,1)}" y="{round(y-ay,1)}" width="{w}" height="{h}"{t}/>')
L={"id":"teleport-name.altaieu","type":"door","anchor":{"map":[1224,1140]},"label":{"text":"Al'Taieu","offset":[78,12],"align":"left"},
"note":"brief: table of exits, Al'Taieu (33), set by hand at (1224, 1140), not exact. Small and pale beside the ruin (N-02): the way leads off from inside the closed rim"}
print(subprocess.run(['./mgpy','svgq.py','label','add',json.dumps(L)],capture_output=True,text=True))

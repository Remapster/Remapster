import subprocess
N=[(920,957,937,957),(920.4,952,938.4,952),(921,946,939.6,947.5),(922.8,939,940.8,944.5),(927,930.5,942.3,941.5),(934,924.6,945,939.4),(942,921,949,938.2)]
S=[(920,1027,936.8,1027),(920,1032,937.7,1032),(920.8,1039,939.2,1036),(922.2,1046,940.6,1040),(923.8,1054,942.2,1042),(932.5,1059,945,1044.3),(941,1063,949,1046.4)]
def add(s): print(subprocess.run(['./mgpy','svgq.py','add','caves',s],capture_output=True,text=True))
for n,L in (('north',N),('south',S)):
    for i,(a,b,c,d) in enumerate(L,1):
        add(f'<path id="stairs-{n}-{i}" data-layer="stairs" class="rm-s-stair" d="M{a},{b} L{c},{d}"/>')
add('<use id="drop-big-cave" data-layer="decorations" href="#rm-one-way" x="1069" y="994" width="112" height="40"/>')
X,Y=1325,927
add(f'<use id="drop-east-tunnel" data-layer="decorations" href="#rm-one-way" x="{X-28.6:.2f}" y="{Y-13.65:.2f}" width="72.8" height="26" transform="rotate(180 {X} {Y})"/>')

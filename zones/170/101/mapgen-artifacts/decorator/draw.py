import re,subprocess
d=re.search(r'id="wall-t73dba"[^>]* d="([^"]+)"',open('drawing.svg').read()).group(1)
def add(area,xml): 
    r=subprocess.run(['./mgpy','svgq.py','add',area,xml],capture_output=True,text=True); print((r.stdout+r.stderr).strip()[-200:])
add('pool',f'<path id="water.pool" class="rm-f-pond" data-layer="water" d="{d}"/>')
pads=[(935,957,5),(927,964,4),(974,955,4),(891,970,4),(916,1008,4),(893,1031,5),(903,1025,4),(976,1015,5),(1020,984,4),(1068,978,5),(1092,989,5),(1104,957,4),(1113,963,5),(1152,998,5),(1140,1029,5),(1129,1043,5),(997,1071,5),(990,1078,4),(959,1106,5),(968,1112,4),(1050,1093,4),(1066,1089,5),(1068,1101,4),(1058,1111,4)]
add('pool',''.join(f'<circle id="pad-{i}" class="rm-f-vegetation rm-s-detail" data-layer="decorations" cx="{x}" cy="{y}" r="{r}"/>' for i,(x,y,r) in enumerate(pads,1)))
for n,x,y,a in(('north',1012,882,'M1000,864 A22,22 0 0 1 1024,864'),('west',883,1136,'M863,1141 A20,20 0 0 0 879,1157'),('east',1141,1136,'M1161,1141 A20,20 0 0 1 1145,1157')):
    add('hall',f'<circle id="dome-{n}-top" class="rm-s-detail" data-layer="landmarks" cx="{x}" cy="{y}" r="6"/><path id="dome-{n}-foot" class="rm-s-detail" data-layer="landmarks" d="{a}"/>')
add('warp-chamber',''.join(f'<path id="stair-{i}" class="rm-s-stair" data-layer="stairs" d="M{x},1557 L{x},1578"/>' for i,x in enumerate((1209,1214,1219,1224),1)))
K=.65
for area,n,x,y,r in(('hall','west',832,987,90),('hall','east',1192,987,90),('north-tunnel','north',1012,697,-90)):
    add(area,f'<use id="drop-{n}" href="#rm-one-way" data-layer="decorations" x="{x-44*K:.1f}" y="{y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({r} {x} {y})"/>')

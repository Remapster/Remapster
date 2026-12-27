import re,subprocess
def run(area,s): subprocess.run(['./mgpy','svgq.py','add',area,s],check=True)
treads=' '.join(f'M1018,{y} L1030,{y}' for y in range(918,939,5))
for i,y in enumerate(range(918,939,5),1):
    run('north-stairs',f'<path id="stairs.north.{i}" data-layer="stairs" class="rm-s-stair" d="M1018,{y} L1030,{y}"/>')
for n,a,x,y in(('west','hall',982,1098),('east','hall',1066,1098),('balcony','hall',1024,1125)):
    h=10 if n!='balcony' else 9
    run(a,f'<path id="basin.{n}.base" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M{x-h},{y-h} L{x+h},{y-h} L{x+h},{y+h} L{x-h},{y+h} Z"/>')
    run(a,f'<circle id="basin.{n}.water" data-layer="landmarks" class="rm-f-pond rm-s-water_edge" cx="{x}" cy="{y}" r="6"/>')
nw='M1002,1028 L1011,1028 C1017,1028 1019,1034 1016,1037 L1005,1048 C1002,1051 996,1049 996,1043 L996,1034 C996,1030 998,1028 1002,1028 Z'
for n,fx,fy in(('nw',0,0),('ne',1,0),('sw',0,1),('se',1,1)):
    d=re.sub(r'(\d+),(\d+)',lambda m:f'{2048-int(m[1]) if fx else m[1]},{2112-int(m[2]) if fy else m[2]}',nw)
    run('hall',f'<path id="column-base.{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="{d}"/>')

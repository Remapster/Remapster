import re
for m in '12':
    s=open(f'maps/{m}/decor.svg').read()
    for i,d in re.findall(r'<path id="(water[^"]*)"[^>]* d="([^"]*)"',s):
        P=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
        print(m,i,'x',min(p[0] for p in P),max(p[0] for p in P),'y',min(p[1] for p in P),max(p[1] for p in P),'ends',[p for p in P if p[1]<750 or p[0]<665])
s=open('maps/1/drawing.svg').read()
for i in range(105,112): print(i,re.search(rf'id="wall-{i}"[^>]* d="([^"]*)"',s).group(1))
s=open('maps/1/heightmap.island.json').read(); print(s[:700])

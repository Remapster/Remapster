import re
for m in (9,8,10,4):
    for f in ('drawing','decor'):
        s=open(f'maps/{m}/{f}.svg').read()
        for t in re.findall(r'<(?:path|polyline|line|polygon)\b[^>]*>',s):
            if 'water_edge' in t or 'shore' in t: print(m,f,t[:230])
s=open('maps/10/decor.svg').read()
d=re.search(r'id="water.sea"[^>]* d="([^"]*)"',s)[1]
for sub in d.split('M')[1:]:
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',sub)];xs,ys=zip(*p);print('sea part',min(xs),min(ys),max(xs),max(ys),len(p))
for m in (3,4,5,6,7,8,9,10):
    s=open(f'maps/{m}/drawing.svg').read()
    print(m,'walls with ids near doors/bridges:',len(re.findall('id="wall',s)))
s=open('maps/6/drawing.svg').read()
for t in re.findall(r'<path\b[^>]*>',s):
    d=re.search(r' d="([^"]*)"',t)[1]
    if len(d)<45 and 'wall' in t: print(6,t)

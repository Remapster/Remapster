import re,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
f=lambda n,p:{i:[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)] for i,d in re.findall(r'id="(%s)"[^>]* d="([^"]+)"'%p,(r/n).read_text())}
b=f('decor.svg',r'basin-\d+')
w={tuple(v):k for k,v in f('drawing.svg',r'wall-[^"]+').items()}
def norm(p):
    x0=min(a for a,_ in p);x1=max(a for a,_ in p);y0=min(c for _,c in p);y1=max(c for _,c in p);o=[]
    return [frozenset(((x-x0) if not fx else x1-x,(y-y0) if not fy else y1-y) for x,y in p) for fx in(0,1) for fy in(0,1)]
ref=norm(b['basin-1'])[0]
for k,v in b.items(): print(k,'fill=wall',w.get(tuple(v)),'same shape',ref in norm(v))
print('pads left', (r/'decor.svg').read_text().count('teleporter-pad'),(r/'map.svg').read_text().count('teleporter-pad'))

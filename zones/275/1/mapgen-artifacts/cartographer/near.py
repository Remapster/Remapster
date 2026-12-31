import re,sys
m=open('preview/map.svg',encoding='utf-8').read()
for t in re.findall(r'<path[^>]*rm-m-wall_built[^>]*>',m):
    d=re.search(r' d="([^"]*)"',t)[1]; p=[(float(x)*4,float(y)*4) for x,y in re.findall(r'([\d.]+),([\d.]+)',d)]
    if any((895<x<925 and 990<y<1020) or (1340<x<1356 and 875<y<905) for x,y in p):
        print('  ',(re.search(r'id="([^"]*)',t) or ['','-'])[1],re.findall(r'linecap:\w+',t),[q for q in p][-4:] if len(p)>6 else p)

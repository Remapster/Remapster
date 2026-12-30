import re
for f,s in(('drawing.svg',1),('map.svg',None),('original.svg',None)):
    t=open(f).read()
    for m in re.finditer(r'<path[^>]*>',t):
        p=m.group(0); i=re.search(r'\bid="([^"]*)"',p); d=re.search(r'\bd="([^"]*)"',p)
        if not d: continue
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d.group(1))]
        q=list(zip(n[::2],n[1::2]))
        for k in(1,4):
            h=[(round(x*k,1),round(y*k,1)) for x,y in q if 1448<x*k<1474 and 1122<y*k<1150]
            if h and ('wall' in (i.group(1) if i else '') or 'floor' in (i.group(1) if i else '')): print(f,i.group(1),h[:14])

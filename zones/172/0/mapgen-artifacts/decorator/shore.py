import re
s=open('drawing.svg').read(); c=open('out/decor.svg').read()
d=re.search(r'id="water.canal"[^>]*? d="([^"]*)"',c).group(1)
P=set(re.findall(r'(-?\d+),(-?\d+)',d))
for i in ['wall-3','wall-t18253','wall-tc844c','wall-4','wall-5']:
    m=re.search(r'<path[^>]*id="%s"[^>]*>'%i,s)
    if not m: print(i,'GONE'); continue
    q=re.findall(r'(-?\d+),(-?\d+)',re.search(r' d="([^"]*)"',m.group(0)).group(1))
    print(i,len(q),'missing in canal:',[x for x in q if x not in P])

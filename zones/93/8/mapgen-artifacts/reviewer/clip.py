import re
s=open('map.svg').read()
for m in re.finditer(r'<(path|rect|image|clipPath|mask|g)\b[^>]*>',s):
    t=m.group(0); i=re.search(r'\bid="([^"]*)"',t)
    if not i: continue
    d=re.search(r'\bd="([^"]*)"',t)
    if d:
        pts=[(float(a)*4,float(b)*4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d.group(1))]
        n=[p for p in pts if 1050<p[0]<1067 and 968<p[1]<1003]
        if n: print(i.group(1),re.sub(r'\bd="[^"]*"','',t)[:200],n[:14])

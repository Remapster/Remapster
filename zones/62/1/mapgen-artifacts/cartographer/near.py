import re
t=open('out/drawing.svg').read()
for m in re.finditer(r'<path id="([^"]*)"[^>]*? d="([^"]*)"',t):
    q=[p for p in re.findall(r'[-\d.]+,[-\d.]+',m[2]) if 1205<=float(p.split(',')[0])<=1270 and 845<=float(p.split(',')[1])<=900]
    if q: print(m[1],q)

import re
t=open('out/drawing.svg').read()
d=re.search(r'id="floor-1" .*? d="([^"]*)"',t).group(1)
for i,s in enumerate(d.split('Z')):
    P=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)]
    for j,p in enumerate(P):
        if 1535<=p[0]<=1630 and 580<=p[1]<=745: print(i,len(P),j,p)

import re
s=open('preview/map.svg').read()
g=re.search(r'<g id="tone".*?</g>',s,re.S)
for m in re.finditer(r'<path id="([^"]+)"([^>]*?) d="([^"]*)"',g.group(0) if g else ''):
    n=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[3])]
    xs=[p[0] for p in n];ys=[p[1] for p in n];print('  ',m[1],m[2],len(n),[4*0+min(xs),min(ys),max(xs),max(ys)])

import re
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1"[^>]*? d="([^"]*)"',s).group(1)
for i,p in enumerate(re.findall(r'M[^M]*',d)):
    pts=[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',p)]
    xs=[a for a,b in pts];ys=[b for a,b in pts]
    print(i,len(pts),min(xs),min(ys),max(xs),max(ys), p[:900] if i else '')

import re
for l in open('drawing.svg'):
    m=re.search(r'id="(wall-\d+)".*? d="([^"]*Z)"',l)
    if m:
        p=[tuple(map(float,x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
        xs=[a for a,b in p]; ys=[b for a,b in p]
        print(m[1],min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys))

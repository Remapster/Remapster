import re
s=open('drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s).group(1)
for i,p in enumerate(re.findall(r'M[^M]+',d)):
    q=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',p)]
    A=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))/2/10.24
    xs,ys=zip(*q); print(i,len(q),round(A),min(xs),min(ys),max(xs),max(ys),p[:30])

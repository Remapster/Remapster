import re
t=open('drawing.svg').read()
P={}
for m in re.finditer(r'<path id="(wall-(\d+))"[^>]* d="([^"]*)"',t):
    n=int(m[2])
    if n<=63 or n==98: P[n]=(m[3],[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[3])])
def inside(p,poly):
    x,y=p;c=False
    for i in range(len(poly)):
        (a,b),(e,f)=poly[i-1],poly[i]
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a:c=not c
    return c
if __name__=='__main__':
    for n,(d,p) in P.items():
        print(n,len(p),re.sub(r'[\d., -]','',d),[k for k in P if k!=n and inside(p[0],P[k][1])],(min(a for a,b in p),min(b for a,b in p)))

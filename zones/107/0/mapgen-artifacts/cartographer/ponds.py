import re,json
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
ids=[21,24,27,30,32,35,36,39,40,25,42,45,46,49]
for i in ids:
    s,n=re.subn(r'(<path id="wall-%d" [^>]*?) data-pit="1"'%i,r'\1',s); assert n==1,i
assert 'data-pit' not in s
open(p,'w',encoding='utf-8',newline='').write(s)
def pts(d): return [tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
def inside(x,y,P):
    r=False
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: r=not r
    return r
floors=[(m[0],m[1]) for m in re.findall(r'<path id="(floor-[^"]*)"[^>]* d="([^"]*)"',s)]
C=[(687,977),(627,1007),(653,1035),(594,1040),(619,1044),(641,1057),(625,1063),(655,1082),(639,1087),(721,1011),(661,1101),(685,1105),(628,1108),(623,1136)]
for x,y in C:
    w=[i for i in ids if inside(x,y,pts(re.search(r'id="wall-%d"[^>]* d="([^"]*)"'%i,s)[1]))]
    f=[k for k,d in floors if sum(inside(x,y,pts(q)) for q in d.split('Z') if q.strip())%2]
    print((x,y),w,'floor at centre:',f)
main=[frozenset(pts(q)) for k,d in floors for q in d.split('Z') if q.strip()]
for i in ids:
    P=set(pts(re.search(r'id="wall-%d"[^>]* d="([^"]*)"'%i,s)[1]))
    print(i,'own hole' if P in main else ['shared hole' for h in main if len(P&h)>=len(P)-3 and len(h)<60])

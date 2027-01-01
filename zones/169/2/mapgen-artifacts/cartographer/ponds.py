import re
p='out/drawing.svg'; s=open(p).read()
def pts(d): return [tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
def area(q): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
def rect(x,y,X,Y): return [(x,y),(X,y),(X,Y),(x,Y)]
def ledge(i): return pts(re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1))
L=[ledge(i) for i in 'ledge-t180d3 ledge-t892c8 ledge-42 ledge-43 ledge-td8376 ledge-t9421b ledge-49 ledge-50'.split()]
L+=[rect(995,859,1001,869),rect(919,1307,925,1317),rect(1115,918,1125,925),rect(795,1123,805,1129),rect(1115,1111,1125,1117)]
done=0
def inside(pt,poly):
    x,y=pt;c=False
    for (a,b),(e,f) in zip(poly,poly[1:]+poly[:1]):
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
    return c
for q in L:
    c=(sum(a for a,_ in q)/len(q)+.1,sum(b for _,b in q)/len(q)+.1)
    hit=0
    for m in list(re.finditer(r'<path id="(floor-\d+)" data-layer="(floor-L\d)"[^>]* d="([^"]+)"',s)):
        d=m.group(3); f=pts(d.split('Z')[0])
        if inside(c,f):
            r=q if area(q)*area(f)<0 else q[::-1]
            s=s.replace('d="'+d+'"','d="'+d+' M'+' L'.join('%d,%d'%t for t in r)+' Z"',1); hit+=1
            print(c,m.group(1),m.group(2))
    assert hit==1,(c,hit)
n=125
for gid,ds in {'north-west-hall':['M914,1034 L920,1034','M906,1042 L906,1048'],'south-east-hall':['M1000,1142 L1006,1142','M1014,1128 L1014,1134']}.items():
    i=s.index('<g id="%s"'%gid); j=s.index('</g>',i)
    t=''
    for d in ds: t+='<path id="shore-%d" data-layer="walls" class="rm-s-water_edge" data-landing="1" d="%s"/>\n'%(n,d); n+=1
    s=s[:j]+t+s[j:]
open(p,'w').write(s)

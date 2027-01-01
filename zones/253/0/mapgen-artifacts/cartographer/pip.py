import re
P=[(580,1045),(650,1082),(644,1098),(804,1354),(890,1302),(842,1306),(885,1316),(854,1338)]
s=open('out/drawing.svg').read()
subs=0
for t in re.findall(r'<path\b[^>]*floor-L[^>]*>',s):
    d=re.search(r'\sd="([^"]*)"',t)[1]; i=re.search(r'id="([^"]*)"',t)[1]
    ss=[x for x in re.split(r'(?=M)',d) if x.strip()]
    if len(ss)>1: print(i,'subpaths',len(ss))
    for p in P:
        c=0
        for x in ss:
            n=[float(v) for v in re.findall(r'-?[\d.]+',x)];q=list(zip(n[::2],n[1::2]))
            for (a,b),(e,f) in zip(q,q[1:]+q[:1]):
                if (b>p[1])!=(f>p[1]) and p[0]<(e-a)*(p[1]-b)/(f-b)+a: c^=1
        if c: print(p,'in',i)

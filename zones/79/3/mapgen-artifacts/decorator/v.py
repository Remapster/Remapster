import re,sys
f=float(sys.argv[1]); s=open('scratch/keep.svg').read()
def g(m):
    a=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]
    (x,y),(u,v)=a[-2:]
    t=min(1,(f-x)/(u-x) if u>f else 1,(f-y)/(v-y) if v>f else 1)
    a[-1]=(round(x+t*(u-x)),round(y+t*(v-y)))
    return m[1]+'M'+' L'.join('%g,%g'%p for p in a)+'"'
open('out/decor.svg','w').write(re.sub(r'(id="coast-(?:139-1|117-2|118-2|140-2|141-1|141-2)"[^>]* d=")([^"]*)"',g,s))

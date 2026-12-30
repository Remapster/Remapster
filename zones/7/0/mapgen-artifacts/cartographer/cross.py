import sys;sys.path[:0]=['.','scratch']
from probe import *
# cross x0,y0 x1,y1 n
for a in sys.argv[1:]:
    x0,y0,x1,y1,n=map(float,a.split(','));n=int(n)
    L=[f'{round(x0+(x1-x0)*i/n,2):g},{round(y0+(y1-y0)*i/n,2):g}' for i in range(n+1)];probe(L)
    print(a,' | '.join(f'{q}:'+','.join(f'{v:.0f}' for v in main(q)) for q in L),flush=True)

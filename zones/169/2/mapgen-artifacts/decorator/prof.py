import sys
from PIL import Image
import numpy as np
a=np.array(Image.open('heightmap.canal.webp').convert('RGBA'))
print(a.shape,file=sys.stderr)
for line in sys.stdin:
    p=line.split()
    if not p: continue
    n=p[0]; x0,y0,x1,y1=map(float,p[1:5])
    k=int(max(abs(x1-x0),abs(y1-y0))*2)
    out=[];last=None
    for i in range(k+1):
        x=x0+(x1-x0)*i/k; y=y0+(y1-y0)*i/k
        r=a[int(y*2),int(x*2)]
        h=None if r[3]==0 else round(-32.05+int(r[0])*0.2239,1)
        if h!=last:
            out.append(f"{(x if abs(x1-x0)>=abs(y1-y0) else y):g}:{h}"); last=h
    print(n,' '.join(out))

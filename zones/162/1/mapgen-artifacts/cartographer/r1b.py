s=open('out/drawing.svg').read()
for a,b in [('d="M1003,803 L1013,803 L1013,835 L1003,835 Z"','data-covered="no" d="M1003,803 L1013,803 L1013,831 L1003,831 Z"'),('d="M1003,1277 L1013,1277 L1013,1309 L1003,1309 Z"','data-covered="no" d="M1003,1281 L1013,1281 L1013,1309 L1003,1309 Z"')]:
    assert s.count(a)==1; s=s.replace(a,b)
open('out/drawing.svg','w').write(s)

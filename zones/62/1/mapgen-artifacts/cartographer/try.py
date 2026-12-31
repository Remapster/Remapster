import re,sys
p='out/drawing.svg'; t=open(p).read()
t,n=re.subn(r'(id="floor-15"[^>]*? d=")[^"]*',lambda m:m[1]+sys.argv[1],t); assert n==1
open(p,'w').write(t)

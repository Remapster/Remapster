import re,sys
p='out/drawing.svg';s=open(p).read()
for m in sys.argv[1].split(';'):
    a,b=m.split(); s,n=re.subn(r'(?<![\d,])'+a+r'(?!\d)',b,s); print(a,b,n)
open(p,'w').write(s)

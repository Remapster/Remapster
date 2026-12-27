import re,itertools
p='out/drawing.svg';s=open(p).read();c=itertools.count(1)
s=re.sub(r'id="floor-[a-z][^"]*"',lambda m:f'id="floor-{next(c)}"',s);open(p,'w').write(s)

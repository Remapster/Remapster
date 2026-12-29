import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'(id="pond-edge-[^>]* d=")([^"]+)',lambda m:m[1]+re.sub(r'\d+\.\d+',lambda n:str(round(float(n[0]))),m[2]),s)
open(p,'w').write(s)

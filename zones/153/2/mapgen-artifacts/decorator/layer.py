import re
p='out/decor.svg';s=open(p).read()
s=re.sub(r'(<path id="shore\.[a-z]+" data-layer=)"water"',r'\1"decorations"',s)
open(p,'w').write(s)

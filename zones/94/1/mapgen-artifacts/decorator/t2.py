import re
s=open('scratch/keep.svg').read()
s,n=re.subn(r'(id="culinarians-link-sides"[^>]* d=")[^"]*',r'\1M587.8,1083.1 L600.7,1078.8 Z M592.3,1096.2 L605.3,1091.9 Z',s); assert n==1
open('out/decor.svg','w').write(s)

import re
p='out/decor.svg'; s=open(p).read()
n=s.count('data-layer="water" class="rm-f-water"'); assert n==7,n
s=s.replace('data-layer="water" class="rm-f-water"','data-layer="water" class="rm-f-pond"')
s,k=re.subn(r'<path id="shell(-ribs)?" .*?/>\n','',s); assert k==2,k
open(p,'w').write(s)

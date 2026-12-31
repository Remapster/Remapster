import re
p='out/drawing.svg'; s=open(p).read()
a=s.index('d="M366,448'); b=s.index('L496,544 L514,548',a)
s=s[:a]+'d="M'+s[b+1:]
old=' L496,505 L480,503 L458,494 L424,497 L412,490 L405,473 L394,461 L402,458 L402,448 Z'
assert s.count(old)==1
s=s.replace(old,' L496,505 Z')
s,n=re.subn(r'<g id="northwest-chamber".*?</g>\n','',s,flags=re.S); assert n==1
g='<g id="gate-tunnel" data-name="Gate tunnel">\n'; assert g in s
s=s.replace(g,g+'<path id="floor-9" class="rm-f-floor_field" data-layer="context" d="M496,505 L480,503 L464,496 L464,531 L474,532 L496,544 Z"/>\n')
open(p,'w').write(s)

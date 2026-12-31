import re
p='out/drawing.svg'; s=open(p).read()
n,k=re.subn(r'<g id="tower-(?:northwest|north|middle|southwest|east|south)".*?</g>\n','',s,flags=re.S)
assert k==6,k
open(p,'w').write(n); print('groups removed',k,'tower left:',n.count('tower'))

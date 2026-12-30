import re
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="pond\.(north|middle|south)"[^>]*/>\n','',s)
assert n==3; open(p,'w').write(s)

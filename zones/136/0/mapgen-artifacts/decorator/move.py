import re
p='out/decor.svg'; s=open(p).read()
u=re.findall(r'<use id="tower-\d-stencil".*?/>\n',s); assert len(u)==6
s=re.sub(r'<g id="tower-\d".*?</g>\n','',s,flags=re.S)
s=s.replace('<g id="snowfields" data-name="Snowfields">\n','<g id="snowfields" data-name="Snowfields">\n'+''.join(x.replace('-stencil','') for x in u))
open(p,'w').write(s)

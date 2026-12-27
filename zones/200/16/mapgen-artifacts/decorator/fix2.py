import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<g id="flight-\d"[^>]*>\n','',s); s=s.replace('</g>\n</g>\n</svg>','</g>\n</svg>')
s=re.sub(r'(stair-\d+"[^\n]*/>)\n</g>\n(?=<path id="stair)',r'\1\n',s)
for i,x in zip(range(6,16),(871,875,879,883,887,904,908,912,916,920)):
    s=re.sub(r'(id="stair-%d"[^>]* d=")[^"]*'%i,lambda m:m[1]+f'M{x},795 L{x},805',s)
open(p,'w').write(s)

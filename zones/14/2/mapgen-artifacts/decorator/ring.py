import re,sys
r=sys.argv[1]
s=open('out/decor.svg').read()
s=re.sub(r'<(path|circle) id="machine-[^>]*/>\n','',s)
b=''.join(f'<circle id="machine-{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="894" cy="{y}" r="{r}"/>\n' for n,y in (('north',960),('south',1088)))
s=s.replace('</g>\n<g id="landing"',b+'</g>\n<g id="landing"')
open('out/decor.svg','w').write(s)

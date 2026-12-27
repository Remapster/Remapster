import re
p='out/decor.svg'; s=open(p).read()
s=s.replace('<g id="outpost" data-name="Outpost">','<g id="stone-tower" data-name="Stone Tower">')
for g in ['exit-east-sarutabaruta-south','exit-east-sarutabaruta-north','exit-giddeus','exit-port-windurst','exit-balgas-dais']:
    s,n=re.subn(r'<g id="%s"[^>]*>\n</g>\n'%g,'',s); assert n==1,g
s=s.replace('data-name="Exit to Windurst Waters"','data-name="Exit to Windurst Waters [S]"')
s=s.replace('<g id="northwest-tower"','<g id="west-cave" data-name="West Cave">\n</g>\n<g id="fort-way" data-name="Way to Fort Karugo-Narugo [S]">\n</g>\n<g id="exit-fort-karugo-narugo" data-name="Exit to Fort Karugo-Narugo [S]">\n</g>\n<g id="northwest-tower"')
open(p,'w').write(s)

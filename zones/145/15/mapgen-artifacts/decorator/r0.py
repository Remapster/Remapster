import re
p='out/decor.svg'; s=open(p).read()
css=open('style/tokens.css').read().strip()
s,n=re.subn(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+css+'\n'+m[2],s,flags=re.S); assert n==1
for a,b in [('x="789" y="787" width="6"','x="789" y="786" width="5"'),
 ('x="798" y="785" width="6"','x="798" y="785" width="4"'),
 ('x="806" y="788" width="5"','x="806" y="787" width="4"'),
 ('x="786" y="794" width="4" height="6"','x="786" y="794" width="4" height="5"'),
 ('cx="787" cy="809"','cx="787" cy="810"')]:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)

import re,itertools
p='out/drawing.svg'; s=open(p).read(); n=itertools.count(23)
s=re.sub(r'id="rock-c[^"]*"',lambda m:'id="wall-%d"'%next(n),s); open(p,'w').write(s)
p='out/handoff.json'; s=open(p).read()
assert 'ids rock-c...:' in s
open(p,'w').write(s.replace('ids rock-c...:','ids wall-23 to wall-32:'))

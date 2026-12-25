p='out/drawing.svg'; s=open(p).read()
a='L770,731 L771,728 L769,728"'
assert s.count(a)==1
open(p,'w').write(s.replace(a,'L770,731"'))

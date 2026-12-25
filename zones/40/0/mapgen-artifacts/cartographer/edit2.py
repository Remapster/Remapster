p='out/drawing.svg'; s=open(p).read()
a='L776,738 L769,736 L770,733 L775,732 L771,728'
assert s.count(a)==2
s=s.replace(a,'L776,737 L770,736 L770,731 L771,728')
open(p,'w').write(s)

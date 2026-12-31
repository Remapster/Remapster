p='out/drawing.svg';s=open(p).read()
a=' L1600,756 L1613,755 L1626,736'
assert s.count(a)==1
s=s.replace(a,'"/>\n<path id="auto" class="rm-s-wall" data-layer="walls" d="M1613,755 L1626,736')
open(p,'w').write(s)

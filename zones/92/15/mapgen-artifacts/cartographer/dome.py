import re
p='out/drawing.svg'; s=open(p).read()
for i in ('floor-11','floor-12'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
outer='1500,960 1498,956 1498,938 1501,926 1504,914 1503,900 1503,888 1504,878 1508,872 1516,865 1528,863 1544,863 1556,865 1564,872 1568,878 1569,888 1569,900 1568,914 1571,926 1574,938 1574,956 1571,960'.split()
inner='1563,960 1561,956 1562,938 1560,932 1552,929 1544,928 1536,930 1528,928 1520,929 1511,933 1510,938 1510,956 1508,960'.split()
P=lambda l:'M'+' L'.join(l)
g=f'''<g id="qulun-dome" data-name="Qulun Dome">
<path id="floor-13" data-layer="floor-L0" class="rm-f-floor_field" d="{P(outer+inner)} Z"/>
<path id="wall-t28098" data-layer="walls" class="rm-s-wall" d="{P(outer)}"/>
<path id="wall-t9467a" data-layer="walls" class="rm-s-wall" d="{P(inner)}"/>
</g>
'''
assert 'qulun-dome' not in s
s=s.replace('</svg>',g+'</svg>')
open(p,'w').write(s)

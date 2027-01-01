import re
p='out/drawing.svg'; s=open(p).read()
P="807,922 808,920 812,920 830,934 832,941 838,946 845,949 858,960 862,967 862,979 861,988 856,988 852,985 851,979 845,973 839,973 837,975 832,978 826,983 821,987 809,975 805,967 808,961 813,954 812,951 814,947 813,941 808,934"
m=re.search(r'<polygon id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" points="([^"]+)"/>',s)
d=lambda q:'M'+' L'.join(q.split())+' Z'
s=s.replace(m[0],f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d(m[1])} {d(P)}"/>')
s,n=re.subn(r'<polyline id="ledge-t8c133".*?/>\n',f'<polygon id="wall-1" class="rm-s-wall" data-layer="walls" points="{P}"/>\n',s); assert n==1
a='807,902 807,914 804,923 801,930"'; assert a in s
s=s.replace(a,'807,902 807,914 808,920"')
open(p,'w').write(s)

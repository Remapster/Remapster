import re
P='out/decor.svg'; s=open(P).read()
s,n=re.subn(r'<path id="pond-edge".*?/>','<path id="pond-edge" data-layer="decorations" class="rm-s-water_edge" d="M1208,801 L1206,810 L1200,815 L1195,826 L1195,838 L1204,846 L1205,852 L1208,857 L1211,864 M1224,801 L1226,810 L1233,816 L1237,827 L1238,836 L1228,842 L1227,849 L1220,854 L1219,865"/>',s);assert n==1
s=s.replace('cx="1237" cy="929" r="5"','cx="1238" cy="929" r="4"').replace('cx="1237" cy="929" r="1.5"','cx="1238" cy="929" r="1.5"')
s=re.sub(r'<use id="one-way.*?/>\n','',s)
a=''.join(f'<use id="one-way-{n}" data-layer="decorations" href="#rm-one-way" x="{x-17.6:.1f}" y="{y-8.4:.1f}" width="44.8" height="16" transform="rotate({r} {x} {y})"/>\n' for n,x,y,r in(('south',1186,877,93),('north',1246,867,-96)))
s=re.sub(r'(<path id="pond-rocks".*?/>\n)',lambda m:m[1]+a,s)
open(P,'w').write(s)

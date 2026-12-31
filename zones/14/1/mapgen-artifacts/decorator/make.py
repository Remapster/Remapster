import re
p='out/decor.svg'; s=open(p).read()
def grp(g,body):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)(.*?)(</g>)'%g, lambda m:m[1]+body+m[3], s, count=1, flags=re.S)
h=''
for i,x in enumerate([664,669,674,679,684,688],1):
    h+=f'<path id="stair-west-{i}" data-layer="stairs" class="rm-s-stair" d="M{x},1012 L{x},1036"/>\n'
h+='<circle id="platform-ring" data-layer="landmarks" class="rm-s-decoration" cx="636" cy="1024" r="18"/>\n'
h+='<path id="platform-star" data-layer="landmarks" class="rm-s-decoration" d="M630,1014 L636,1016 L642,1014 L643,1019 L647,1024 L643,1029 L642,1034 L636,1032 L630,1034 L629,1029 L625,1024 L629,1019 Z"/>\n'
for n,y in (('north',960),('south',1088)):
    h+=f'<circle id="teleporter-{n}" data-layer="landmarks" class="rm-s-building" cx="894" cy="{y}" r="13"/>\n'
    h+=f'<circle id="teleporter-{n}-inner" data-layer="landmarks" class="rm-s-decoration" cx="894" cy="{y}" r="7"/>\n'
grp('hall',h)
l=''
for i,x in enumerate([866,876,885,895,904,913,923,932,942,951,961],1):
    l+=f'<path id="stair-main-{i}" data-layer="stairs" class="rm-s-stair" d="M{x},1004 L{x},1044"/>\n'
grp('landing',l)
open(p,'w').write(s)

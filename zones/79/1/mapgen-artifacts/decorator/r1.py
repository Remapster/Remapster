import re
p='out/decor.svg'; s=open(p).read()
s=s.replace('<use id="camp-tent" href="#rm-hut" data-layer="landmarks" x="1390" y="1139"','<use id="camp-tent" href="#rm-hut" data-layer="landmarks" x="1388" y="1138"')
a='<g id="west" data-name="Western Part">\n'
assert a in s and 'pond-cleft' not in s
d=open('drawing.svg').read()
new=''
for w,n in(('wall-81','north'),('wall-82','south')):
    path=re.search(r'id="%s"[^>]* d="([^"]*)"'%w,d)[1]
    new+=f'<path id="water.pond-cleft-{n}" class="rm-f-pond" data-layer="water" d="{path}"/>\n'
open(p,'w').write(s.replace(a,a+new))

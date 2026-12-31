import re
d=open('drawing.svg').read(); p='out/decor.svg'; s=open(p).read()
css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+css+'\n'+m[2],s,flags=re.S)
# the hollows with water, each inside the cartographer's closed line
for wid,name in (('wall-66','west'),('wall-69','north'),('wall-67','south'),('wall-68','east')):
    i=d.index(f'id="{wid}"'); g=re.findall(r'<g id="([^"]+)"',d[:i])[-1]
    path=re.search(r' d="([^"]+)"',d[i:])[1]
    el=f'<path id="water.hollow-{name}" data-layer="water" class="rm-f-pond" d="{path}"/>\n'
    print(wid,g)
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+el,s); assert n==1,g
if 'id="west-cave"' not in s:
    s=s.replace('</svg>','<g id="west-cave" data-name="West cave">\n</g>\n</svg>')
open(p,'w').write(s)

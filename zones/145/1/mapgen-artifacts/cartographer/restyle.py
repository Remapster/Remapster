import re
p='out/drawing.svg'; s=open(p).read()
tok={m[1]:m[0] for m in re.finditer(r'^\.(rm-[\w-]+)\{.*\}$',open('style/tokens.css').read(),re.M)}
# tunnels: shown openly on the game map -> natural ground, solid walls
s=s.replace('"rm-f-paper"','"rm-f-floor_field"').replace('"rm-s-detail"','"rm-s-wall"')
# pond edges in the floor are the decorator's (S-04)
for i in('wall-11','wall-12'): s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
# central pit closed, rock an open line round its other side
pit="M912,1312 L913,1302 L917,1292 L924,1290 L933,1294 L938,1304 L946,1313 L950,1323 L948,1330 L940,1334 L929,1330 L921,1322 Z"
s,n=re.subn(r'<path id="wall-10"[^>]*/>','<path id="wall-10" class="rm-s-wall" data-layer="walls" data-pit="1" d="%s"/>'%pit,s); assert n==1
s,n=re.subn(r'(<path id="wall-t2baf1"[^>]* d=")[^"]*"',r'\1M912,1312 L906,1316 L904,1326 L911,1336 L922,1341 L933,1339 L940,1334"',s); assert n==1
# three drop holes to 145/15
O=[(-1,-3),(1,-3),(3,-1),(3,1),(1,3),(-1,3),(-3,1),(-3,-1)]
def ring(x,y): return 'M'+' L'.join(f'{x+a},{y+b}' for a,b in O)+' Z'
for f,g,hs in(('floor-2','west-tunnels',[('hole-north',992,928),('hole-west',864,992)]),('floor-3','east-tunnels',[('hole-east',1120,1056)])):
    d=' '.join(ring(x,y) for _,x,y in hs)
    s,n=re.subn(r'(<path id="%s"[^>]* d="[^"]*)"'%f,lambda m:m[1]+' '+d+'"',s); assert n==1
    add=''.join(f'<path id="{i}" class="rm-s-wall" data-layer="walls" data-hole="1" d="{ring(x,y)}"/>\n' for i,x,y in hs)
    a=s.index('<g id="%s"'%g); e=s.index('</g>',a); s=s[:e]+add+s[e:]
used=sorted(set(re.findall(r'class="(rm-[\w-]+)"',s)))
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+'\n'.join(tok[u] for u in used)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)

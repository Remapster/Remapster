import re,math,json
f='out/drawing.svg'; s=open(f).read()
def attr(i,a):
  global s; n=s.count(f'<path id="{i}"'); assert n==1,i
  s=re.sub(rf'(<path id="{i}"[^>]*?) d="',rf'\1 {a} d="',s,count=1)
for i in ('wall-t31c38','wall-t35ee4','wall-t0d665','wall-15'): attr(i,'data-unreached="1"')
for i in range(21,26): attr(f'floor-{i}','data-covered="yes"')
W={'west':((925,1056),(903,959),[[(63,-15),(87,-15),(91,-11),(97,-7)],[(63,6),(87,5)]]),
 'north':((1156,836),(1224,906),[[(62,-11),(85,-11),(90,-7),(94,-2),(94,3),(90,8),(86,10),(62,10)]]),
 'south':((968,1216),(1026,1138),[[(63,-9),(86,-8),(90,-4),(94,0),(94,5)],[(63,13),(85,14)]])}
n=max(int(q) for q in re.findall(r"id=\"ledge-(\d+)",s)); new=[]
for w,(a,b,ls) in W.items():
  L=math.dist(a,b);ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
  for l in ls:
    n+=1; d=' L'.join(f'{round(a[0]+ux*t-uy*o)},{round(a[1]+uy*t+ux*o)}' for t,o in l)
    e=f'<path id="ledge-{n}" class="rm-s-wall_built" data-layer="walls" d="M{d}"/>\n'; new.append(e)
    g=s.index(f'<g id="wreck-{w}"'); k=s.index('</g>',g); s=s[:k]+e+s[k:]
open(f,'w').write(s); print(''.join(new))
# pale lines that only met end to end left dark dots: one line
s=open(f).read(); g=lambda i:re.search(rf'<path id="{i}"[^>]* d="([^"]+)"/>\n',s)
a,b,c=g('wall-t35ee4')[1],g('wall-t0d665')[1],g('wall-15')[1]
assert a.endswith('L1389,1247') and b=='M1389,1247 L1360,1232' and c.startswith('M1360,1232')
s=s.replace(f'd="{a}"',f'd="{a} L1360,1232{c[len("M1360,1232"):]}"')
for i in ('wall-t0d665','wall-15'): s=s.replace(g(i)[0],'')
open(f,'w').write(s)

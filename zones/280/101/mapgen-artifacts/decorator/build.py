import re,json,subprocess
d=open('drawing.svg').read()
def P(i):
    s=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',s)]
S=json.load(open('style/stencils.json'))
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
bay=P('wall-4')+P('wall-tdc1a3')[1:]+P('wall-5')[::-1]+P('wall-3')[::-1][1:-1]
subs=[bay]
for i in 'wall-6 wall-t2433f wall-te4965 wall-7 wall-8'.split():
    p=P(i); subs.append(p[::-1] if area(p)*area(bay)>0 else p)
path=lambda p,z='Z':'M'+' L'.join('%d,%d'%q for q in p)+(' '+z if z else '')
out={k:[] for k in('garden','beach','north-east-hollow','bay')}
out['bay'].append(f'<path id="water-bay" data-layer="water" class="rm-f-water" d="{" ".join(map(path,subs))}"/>')
n={}
def sten(a,k,x,y,f=1,layer='decorations'):
    s=S[k];n[k]=n.get(k,0)+1
    w,h=s['size_px'];ax,ay=s['anchor_px'];r=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    out[a].append(f'<use id="{k}-{n[k]}" data-layer="{layer}" href="#rm-{k}" x="{r(x-ax*f)}" y="{r(y-ay*f)}" width="{r(w*f)}" height="{r(h*f)}"/>')
def add(a,i,layer,cls,tag): out[a].append(f'<{tag[0]} id="{i}" data-layer="{layer}" class="{cls}" {tag[1]}/>')
L,D='landmarks','decorations'; B='rm-f-paper rm-s-building'; Q='rm-f-paper rm-s-decoration'
# garden
add('garden','straw-heap',D,Q,('circle','cx="1012" cy="759" r="13"'))
add('garden','trough',L,B,('path','d="M1034,751 L1045,748 L1064,748 L1075,751 L1075,764 L1064,767 L1045,767 L1034,764 Z"'))
add('garden','trough-posts',L,'rm-s-building',('path','d="M1034,749 L1034,770 M1075,749 L1075,770"'))
add('garden','hut',L,B,('circle','cx="1278" cy="830" r="11"'))
add('garden','hut-top',L,'rm-s-building',('circle','cx="1278" cy="830" r="3"'))
sten('garden','palm',898,816); sten('garden','palm',917,822,.92); sten('garden','bush-3',908,828)
sten('garden','bush-2',782,890,.9); sten('garden','tuft',1138,784)
sten('beach','palm',740,1040); sten('beach','bush-3',748,1044)
for x,y in[(742,962),(782,1014),(1262,964),(1268,1000)]: sten('beach','tuft',x,y)
sten('north-east-hollow','bush-3',1526,598)
# far beach
sten('bay','palm',1698,1884); sten('bay','palm',1866,1908); sten('bay','palm',1888,1912,.92); sten('bay','bush-3',1877,1922)
# scrub and tree ferns on the heights
for k,x,y,f in[('bush-1',730,590,1),('bush-3',850,606,1),('bush-2',928,596,1.05),('bush-2',1043,671,1),('bush-1',1190,630,.95),('bush-3',726,740,1),
 ('bush-2',545,850,1),('bush-1',650,880,1),('bush-3',461,945,1),('palm',590,640,1),('palm',812,568,.95),('palm',1100,690,1),('palm',1396,825,1),('palm',1360,875,.92),
 ('bush-2',1450,950,1),('bush-1',1690,935,1),('bush-2',505,1690,1),('bush-3',590,1680,1),('bush-1',205,1783,1),('palm',1640,510,1),('bush-3',1625,600,1)]:
    sten('bay' if y>900 else 'garden',k,x,y,f)
s=re.sub(r'(<g id=[^>]*>\n).*?(</g>)',r'\1\2',open('decor.svg').read(),flags=re.S)
for k,v in out.items(): s=re.sub(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m.group(1)+'\n'.join(v)+'\n',s)
open('out/decor.svg','w').write(s)

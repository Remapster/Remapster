import re
from lxml import etree
from shapely.geometry import LineString
from shapely.ops import unary_union
S='{http://www.w3.org/2000/svg}'
tr=[]
for e in etree.parse('walls.svg').iter(S+'path'):
    t=e.get('d').replace('Z','')
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',t)]
    if 'Z' in e.get('d'): p.append(p[0])
    tr.append((e.get('id'),LineString(p)))
used=set(); out=[]; nw=0; nf=0
def tid(p):
    global nw
    b=LineString(p).buffer(3.5); best=(6,None)
    for i,l in tr:
        if i in used: continue
        n=l.intersection(b).length
        if n>best[0] and n>.6*l.length: best=(n,i)
    if best[1]: used.add(best[1]); return best[1]
    nw+=1; return f'wall-{nw}'
def path(p,close): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
def wall(p,layer='walls',cls='rm-s-wall_built'):
    out.append(f'<path id="{tid(p)}" data-layer="{layer}" class="{cls}" d="{path(p,0)}"/>')
def floor(ps,layer,cls='rm-f-floor_built'):
    global nf; nf+=1
    r=' fill-rule="evenodd"' if len(ps)>1 else ''
    out.append(f'<path id="floor-{nf}" data-layer="{layer}" class="{cls}"{r} d="{" ".join(path(p,1) for p in ps)}"/>')
def square(east,south):
    def X(x): return {870:1190,934:1126,895:1166,910:1151}.get(x,2061-x) if east else x
    def Y(y): return 1792-y+256 if south else y
    # base square: north-west, bridges on its east and south side
    T=lambda p:[(X(x),Y(y)) for x,y in p]
    f=lambda ps,*a:floor([T(p) for p in ps],*a); w=lambda p,*a:wall(T(p),*a)
    hole=[(819,819),(979,819),(979,973),(819,973),(819,966),(800,966),(800,826),(819,826)]
    my=lambda p:[(x,1792-y) for x,y in p]
    # floors
    sand=[(893,852),(912,852),(912,870),(928,870),(928,922),(912,922),(912,940),(893,940),(893,922),(877,922),(877,870),(893,870)]
    f([[(890,819),(915,819),(915,864),(934,864),(934,928),(915,928),(915,973),(890,973),(890,928),(870,928),(870,864),(890,864)],sand],'floor-L0')
    out.append(f'<path id="floor-{47+2*south+east}" data-layer="floor-L0" class="rm-f-floor_field" d="{path(T(sand),1)}"/>')
    f([[(819,819),(890,819),(890,864),(870,864),(870,928),(890,928),(890,973),(819,973),(819,966),(800,966),(800,826),(819,826)]],'floor-L0')
    ne=[(915,819),(979,819),(979,875),(934,875),(934,864),(915,864)]
    f([ne],'floor-L0'); f([my(ne)],'floor-L0')
    f([[(934,875),(979,875),(979,917),(934,917)]],'floor-L0')
    for m in (lambda p:p,my):
        f([m([(892,800),(913,800),(913,819),(892,819)])],'floor-L0')
        f([m([(892,770),(913,770),(913,800),(892,800)])],'floor-L0','rm-f-paper')
    f([[(781,800),(998,800),(998,992),(781,992)],hole],'floor-L1')
    # gallery: outer wall, open at the two bridges; inner edge
    w([(944,992),(781,992),(781,800),(998,800),(998,937)])
    w([(998,957),(998,992),(964,992)])
    w([(819,865),(819,819),(979,819),(979,973),(819,973),(819,927)])
    w([(800,826),(800,966)])
    # fence round the pit and its two gate ways
    w([(890,819),(890,864),(870,864),(870,928),(890,928),(890,973)])
    w([(915,819),(915,864),(934,864),(934,928),(915,928),(915,973)])
    # walled bay of the machines
    w([(934,875),(979,875)]); w([(934,917),(979,917)])
    # open sides of the wooden stand
    w([(846,877),(870,877)]); w([(846,915),(870,915)])
    for m in (lambda p:p,my):
        for x,b in ((892,895),(913,910)):
            w(m([(x,800),(x,819)]),'walls-hidden')
            i=out[-1]; out[-1]=i[:i.index(' d=')]+f' d="{path(T(m([(x,808),(x,819)])),0)}"/>'; pier(T(m([(b,804),(x,804),(x,800)])))
        w(m([(892,800),(892,770),(913,770),(913,800)]),'walls','rm-s-trail')
PIER=[18]
def pier(p):
    PIER[0]+=1
    out.append(f'<path id="wall-{PIER[0]}" data-layer="walls-hidden" class="rm-s-wall_built" d="{path(p,0)}"/>')
def group(i,n,fn):
    out.append(f'<g id="{i}" data-name="{n}">'); fn(); out.append('</g>')
group('pit-north-west','North-west pit',lambda:square(0,0))
group('pit-north-east','North-east pit',lambda:square(1,0))
group('pit-south-west','South-west pit',lambda:square(0,1))
group('pit-south-east','South-east pit',lambda:square(1,1))
def bridges():
    for y in (937,1091):
        floor([[(998,y),(1063,y),(1063,y+20),(998,y+20)]],'floor-L1')
        wall([(998,y),(1063,y)]); wall([(998,y+20),(1063,y+20)])
    for x in (944,1097):
        floor([[(x,992),(x+20,992),(x+20,1056),(x,1056)]],'floor-L1')
        wall([(x,992),(x,1056)]); wall([(x+20,992),(x+20,1056)])
group('bridges','Bridges',bridges)
def ent():
    floor([[(725,844),(747,844),(747,885),(800,885),(800,907),(725,907)]],'floor-L0')
    floor([[(725,808),(747,808),(747,844),(725,844)]],'context')
    wall([(747,844),(747,885),(781,885)]); wall([(725,844),(725,907),(781,907)])
    wall([(781,885),(800,885)],'walls-hidden'); wall([(781,907),(800,907)],'walls-hidden')
group('entrance','Entrance corridor',ent)
s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n</svg>'
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))

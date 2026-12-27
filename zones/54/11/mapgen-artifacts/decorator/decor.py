import re,math
s=open('out/decor.svg').read()
s=re.sub(r'<(path|use|circle)[^>]*data-layer="(stairs|landmarks|decorations)"[^>]*/>\n','',s)
def add(a,x):
    global s
    assert f'<g id="{a}"' in s
    s=re.sub(rf'(<g id="{a}"[^>]*>.*?)(</g>)',lambda m:m[1]+x+'\n'+m[2],s,count=1,flags=re.S)
r=round
def ship(area,ax,flights):
    # a flight: centre, then for each side a deck edge (two points, taken as endless) or a half width
    ux,uy=ax;d=math.hypot(ux,uy);ux/=d;uy/=d;px,py=-uy,ux
    n=0
    def reach(c,side,e):
        if not isinstance(e,tuple): return side*e
        (x,y),(X,Y)=e;ex,ey=X-x,Y-y
        t=((x-c[0])*ey-(y-c[1])*ex)/(px*ey-py*ex)
        assert t*side>0,(area,c,t)
        return t-side*1.5
    for c,lo,hi in flights:
        for k in(-4.5,0,4.5):
            q=(c[0]+ux*k,c[1]+uy*k);a,b=reach(q,-1,lo),reach(q,1,hi)
            n+=1;add(area,f'<path id="{area}.stair-{n}" data-layer="stairs" class="rm-s-stair" d="M{q[0]+px*a:.1f},{q[1]+py*a:.1f} L{q[0]+px*b:.1f},{q[1]+py*b:.1f}"/>')
ship('wreck-west',(-23,-93),[((905,988.5),((891,974),(896,998)),((911,970),(917,993))),((908,1026),((904,1022),(915,1060)),5)])
ship('wreck-north',(73,72),[((1201,881),((1207,873),(1223,889)),((1192,887),(1209,905))),((1182,857),((1163,829),(1189,855)),5.5)])
ship('wreck-south',(58,-76),[((1009.5,1165),((998,1160),(1013,1142)),((1016,1173),(1030,1156))),((985,1186),((960,1209),(983,1181)),5.5)])
def rock(area,i,x,y,R,seed):
    k=[1,.88,1.05,.92,1,.86,1.06,.94]; k=k[seed:]+k[:seed]
    q=' L'.join(f'{r(x+R*v*math.cos(j*math.pi/4+.3))},{r(y+R*v*math.sin(j*math.pi/4+.3))}' for j,v in enumerate(k))
    add(area,f'<path id="rock.{i}" data-layer="landmarks" data-unreached="1" class="rm-f-paper rm-s-decoration" d="M{q} Z"/>')
rock('central-reef','north-pool',1102,864,14,0);rock('central-reef','lagoon-1',1114,1040,14,3);rock('central-reef','lagoon-2',1095,1058,11,5)
rock('southern-reef','west-pool',897,1085,12,2);rock('southern-reef','southwest-pool',866,1330,14,6);rock('southern-reef','southwest-low',845,1314,10,1)
def drop(area,i,x,y,a): add(area,f'<use id="drop.{i}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({a} {x} {y})"/>')
drop('western-reef','west-cave',757,921,-50); drop('southern-reef','south-cave',1027,1254,180)
for n,(x,y) in enumerate([(941,608),(928,621),(984,610),(993,654),(930,664),(970,670)],1):
    add('northern-tunnels',f'<circle id="shrine.pillar-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="3"/>')
open('out/decor.svg','w').write(s)

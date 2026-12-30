# boat band (river-boat-band): crescents along the route, narrowed where shore, islet, arrow or name is near
import math
CLS='rm-f-water_line'
ROUTE=[(725,897),(800,897),(840,901),(866,922),(877,960),(892,1000),(895,1030),(905,1056),(930,1070),(960,1062),(984,1040),(1000,1012),(1026,1000),(1056,994),(1080,1002),(1081,1026),(1082,1050),(1106,1082),(1140,1106),(1180,1132),(1225,1165)]
def smooth(p,n=2):
    for _ in range(n):
        q=[p[0]]
        for a,b in zip(p,p[1:]): q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q+[p[-1]]
    return p
R=LineString(smooth(ROUTE))
_l={x['id']:x for x in json.load(open('out/labels.json'))['labels']}['exit.zone_line:z7a2']
_a,_r=_l['anchor']['map'],_l['arrow']
_c,_s=math.cos(math.radians(_r['angle'])),math.sin(math.radians(_r['angle']))
P=lambda d:(_a[0]+_c*d,_a[1]+_s*d)
_t=_r['gap']+_r['length']
ox,oy=_l['label']['offset']
x0,y0=_a[0]+ox,_a[1]+oy   # left edge, middle of the two lines
obst=[LineString([P(_r['gap']),P(_t)]).buffer(2),LineString([P(_t-17),P(_t)]).buffer(7),
      box(x0-2,y0-40,x0+99,y0+49)]
obst+=[Polygon(p) for w in ('wall-27','wall-62') for p in W[w]]   # the two islets
free=unary_union(water).buffer(-5).difference(unary_union(obst).buffer(4))
skipped=[]
n=int(R.length//18)
def wave(i,h):
    t=i*18+(R.length-n*18)/2
    c=R.interpolate(t);a,b=R.interpolate(max(0,t-9)),R.interpolate(min(R.length,t+9))
    L=math.hypot(b.x-a.x,b.y-a.y);u=((b.x-a.x)/L,(b.y-a.y)/L);v=(-u[1],u[0])
    k=h*.24
    for o in sorted(range(-16,17,1),key=abs):
        m=(c.x+v[0]*o,c.y+v[1]*o)
        q=lambda s,f:(m[0]+v[0]*s*h/2+u[0]*f,m[1]+v[1]*s*h/2+u[1]*f)
        A,B_,C,D=q(-1,-k/2),q(1,-k/2),q(0,k*1.5),q(0,k*1.5-h*.22)
        if free.contains(Polygon([A,q(0,k/2),B_])): return A,B_,C,D
    return None
H=[next((h for h in range(40,13,-1) if wave(i,h)),0) for i in range(n+1)]
for _ in range(8):   # widths change softly from wave to wave
    H=[h and min([h]+[x+5 for x in H[max(0,i-1):i+2] if x]) for i,h in enumerate(H)]
d=''
for i,h in enumerate(H):
    w=None
    while h>=12 and not w:
        w=wave(i,h); h-=1
    if not w: skipped.append(tuple(round(z) for z in R.interpolate(i*18).coords[0]));continue
    A,B_,C,D=w
    f=lambda p:f'{p[0]:.1f} {p[1]:.1f}'
    d+=f'M{f(A)} Q{f(C)} {f(B_)} Q{f(D)} {f(A)} Z '
print('widths',H)
print('skipped',skipped)
add('south-centre',f'<path id="boat-band.middle-river" data-layer="decorations" class="{CLS}" d="{d.strip()}"/>')

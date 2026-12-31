import math,re
P='data-layer="%s" class="%s"'
def path(i,layer,cls,d): return f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>'
def pl(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
LM='rm-f-paper rm-s-building'
def brazier(i,x,y):
    h=[(x+dx,y+dy) for dx,dy in((-12,0),(-6,-10),(6,-10),(12,0),(6,10),(-6,10))]
    return [path(i,'landmarks',LM,pl(h,1)),f'<circle id="{i}-fire" data-layer="landmarks" class="rm-s-detail" cx="{x}" cy="{y}" r="4"/>']
mir=lambda pts:[(x,2048-y) for x,y in pts]
dais=[];hall=[];court=[]
# throne
t=[(490,1024),(490,966),(512,966),(518,974),(512,983),(502,985),(502,996),(540,996),(540,1008),(524,1008),(524,1024)]
dais.append(path('throne','landmarks',LM,pl(t+mir(t[1:-1])[::-1],1)))
dais.append(path('throne-seat','landmarks','rm-s-detail',pl([(524,1008),(504,1008),(504,1040),(524,1040)])))
for n,(x,y) in {'n':(591,968),'s':(591,1080)}.items(): dais+=brazier('brazier-dais-'+n,x,y)
b=[(621,973),(610,973),(610,985),(757,985),(757,973),(724,973)]
for n,q in (('n',b),('s',mir(b))): dais.append(path('stair-border-'+n,'landmarks',LM,pl(q,1)))
for k in range(21):
    x=603+6*k; dais.append(path(f'dais-stair-{k+1}','stairs','rm-s-stair',pl([(x+12,986),(x,998),(x,1050),(x+12,1062)])))
# hall
for n,(x,y) in {'bay-n':(676,957),'bay-s':(676,1091),'stair-n':(748,957),'stair-s':(748,1091),'door-n':(1128,960),'door-s':(1128,1088)}.items(): hall+=brazier('brazier-'+n,x,y)
r=[(757,980),(777,962),(762,936),(708,934),(727,918),(720,890),(753,860),(790,884),(802,873),(785,832),(814,815),(836,836),(858,828),(861,798),(877,792),(897,792),(908,834),(927,834),(937,792),(960,792),(974,798),(976,828),(999,836),(1020,815),(1050,833),(1043,855),(1033,873),(1047,884),(1084,860),(1106,886),(1088,912),(1100,933),(1131,930),(1146,962),(1150,980),(1169,977)]
s=mir(r); s[-1]=(1169,1071)
hall.append(path('rock-foot-n','decorations','rm-s-detail',pl(r)))
hall.append(path('rock-foot-s','decorations','rm-s-detail',pl(s)))
# emblem: one third, turned twice
c=(917,1024)
half=[(973,926),(974,958),(994,980),(1002,992),(1006,1006),(1030,1018),(1052,1006),(1058,958),(1008,928),(1083,950),(1084,1024)]
# ctrl/end pairs after first: Q
full=half+mir(half[:-1])[::-1]
def rot(p,a):
    x,y=p[0]-c[0],p[1]-c[1];a=math.radians(a)
    return round(c[0]+x*math.cos(a)-y*math.sin(a)),round(c[1]+x*math.sin(a)+y*math.cos(a))
d=''
for a in (0,120,240):
    q=[rot(p,a) for p in full]
    d+='' if d else 'M%d,%d'%q[0]
    for i in range(1,len(q)-1,2): d+=' Q%d,%d %d,%d'%(*q[i],*q[i+1])
hall.append(path('floor-emblem','decorations','rm-s-detail',d.rsplit(' ',1)[0]+' 973,926 Z'))
for r_ in (55,25): hall.append(f'<circle id="floor-emblem-ring-{r_}" data-layer="decorations" class="rm-s-detail" cx="917" cy="1024" r="{r_}"/>')
# forecourt
for n,(x,y) in {'n':(1224,954),'s':(1224,1094)}.items(): court+=brazier('brazier-court-'+n,x,y)
for k,(x,y,a) in enumerate([(1232,818,10),(1280,833,24),(1323,857,37),(1363,891,48),(1389,932,63)],1):
    a=math.radians(a);u=(math.cos(a)*8,math.sin(a)*8);v=(-u[1],u[0])
    q=[(round(x+i*u[0]+j*v[0]),round(y+i*u[1]+j*v[1])) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
    court.append(path(f'column-n{k}','landmarks',LM,pl(q,1)));court.append(path(f'column-s{k}','landmarks',LM,pl(mir(q),1)))
for k in range(7):
    x=1550+6*k; court.append(path(f'road-stair-{k+1}','stairs','rm-s-stair',pl([(x,976),(x,1072)])))
f='out/decor.svg';s=open('decor.svg').read()
for g,l in(('dais',dais),('hall',hall),('forecourt',court)):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open(f,'w').write(s)

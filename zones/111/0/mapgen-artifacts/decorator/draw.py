import re,math
d=open('drawing.svg').read()
def path(i):
    m=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m)]
f=path('floor-1')
i,j=f.index((1353,983)),f.index((1385,1193))
sea=[(1840,0),(1730,190),(1600,390)]+path('wall-6')[::-1]+f[j:i][::-1]+path('wall-7')+[(1480,1560),(1530,1760),(1560,2048),(2048,2048),(2048,0)]
S=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
def grp(name,els):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)(.*?)(</g>)'%name,lambda m:m.group(1)+'\n'.join(els)+'\n'+m.group(3),s,flags=re.S); assert n==1
s=open('out/decor.svg').read()
grp('coast',['<path id="water.sea" data-layer="water" class="rm-f-water" d="%s Z"/>'%S(sea)])
grp('glacier',['<path id="pond.%s" data-layer="water" class="rm-f-pond" d="%s Z"/>'%(n,S(path(w))) for n,w in(('north','wall-t15ed2'),('middle','wall-tc261f'),('south','wall-t515f1'))])
T={'northwest':(752,912,'n'),'north':(1104,912,'n'),'middle':(1008,1072,'n'),'southwest':(880,1200,'w'),'east':(1232,1040,'w'),'south':(1072,1296,'s')}
D={'n':(0,-1),'w':(-1,0),'s':(0,1)}
for n,(x,y,k) in T.items():
    dx,dy=D[k]; e=[]
    for t,r in enumerate((1,5)):
        cx,cy=x+dx*r,y+dy*r
        e.append('<path id="stair.%s-%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>'%(n,t+1,cx-3*abs(dy),cy-3*abs(dx),cx+3*abs(dy),cy+3*abs(dx)))
    # four buttresses, 60 degrees either side of the stair axis and the porch axis
    b=[]
    for a in (60,120,240,300):
        w=math.atan2(dy,dx)+math.radians(a); c,q=math.cos(w),math.sin(w)
        b.append('M%d,%d L%d,%d'%(round(x+10*c),round(y+10*q),round(x+14*c),round(y+14*q)))
    e.append('<path id="buttress.%s" data-layer="landmarks" class="rm-s-building" d="%s"/>'%(n,' '.join(b)))
    grp('tower-'+n,e)
open('out/decor.svg','w').write(s)

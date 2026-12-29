import json,re,math
g=json.load(open('walkable.geojson'))['features'][0]['geometry']['coordinates'][0]
if g[0]==g[-1]: g=g[:-1]
# openings: (key, end point of the wall that arrives, start point of the wall that leaves), in ring order
op=[('kls',(794,1088),(806,1088)),('kl4',(1011,1192),(1023,1192)),('kl5',(1050,1192),(1062,1192)),
    ('kl6',(1088,1192),(1101,1192)),('kl9',(1256,909),(1256,897)),('klp',(998,960),(986,960)),('klo',(870,960),(858,960))]
def near(p): return min(range(len(g)),key=lambda i:math.dist(g[i],p))
def rdp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1]; L=math.dist(a,b) or 1
    d=[abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L for q in p]
    i=max(range(len(p)),key=lambda k:d[k])
    return [a,b] if d[i]<e else rdp(p[:i+1],e)[:-1]+rdp(p[i:],e)
ids=['wall-tf1ce7','auto','auto','wall-t207f1','auto','wall-t40732','wall-t63a7a']
walls=[]
for k in range(7):
    s=op[k][2]; e=op[(k+1)%7][1]
    i,j=near(s),near(e); n=len(g)
    seg=[g[(i+m)%n] for m in range(((j-i)%n)+1)]
    # drop data points close to the opening: the wall runs straight into it
    seg=[q for q in seg if math.dist(q,s)>5 and math.dist(q,e)>5]
    walls.append([(round(x),round(y)) for x,y in rdp([s]+seg+[e],1.5)])
f=lambda w:' L'.join('%d,%d'%p for p in w)
W='';c=1
for w,i in zip(walls,ids):
    if i=='auto': i='wall-%d'%c; c+=1
    W+=f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="M{f(w)}"/>\n'
F='<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="M'+' L'.join(f(w) for w in walls)+' Z"/>\n'
d={'kls':(0,34),'kl4':(0,34),'kl5':(0,34),'kl6':(0,34),'kl9':(34,0),'klp':(0,-34),'klo':(0,-34)}
C=''
for n,(k,a,b) in enumerate(op):
    x,y=d[k]; C+=f'<polygon id="floor-{n+2}" class="rm-f-floor_field" data-layer="context"{chr(32)+chr(100)+"ata-covered="+chr(34)+"no"+chr(34) if k=="klp" else ""} points="{a[0]},{a[1]} {b[0]},{b[1]} {b[0]+x},{b[1]+y} {a[0]+x},{a[1]+y}"/>\n'
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>',f'<g id="mine-tunnels" data-name="Mine Tunnels">\n{F}{C}{W}</g>\n</svg>'))
print(sum(map(len,walls)),W)

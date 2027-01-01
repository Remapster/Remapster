import math,re
K=.3
spec={'one-way-south':(1183.8,877,84),'one-way-north':(1244.8,867.3,-100),'one-way-west':(1330,928.1,174)}
def info(X,Y,a):
    t=math.radians(a)
    f=lambda x,y:(round(X+K*((x-44)*math.cos(t)-(y-21)*math.sin(t)),1),round(Y+K*((x-44)*math.sin(t)+(y-21)*math.cos(t)),1))
    return dict(tail=f(27.7,20.9),w1=f(54,11.4),w2=f(50.5,32.4),tip=f(78,25.9))
p='out/decor.svg';s=open(p).read()
for i,(X,Y,a) in spec.items():
    print(i,info(X,Y,a))
    l=f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{X-44*K:.1f}" y="{Y-21*K:.1f}" width="33.6" height="12" transform="rotate({a} {X} {Y})"/>'
    if f'id="{i}"' in s: s=re.sub(rf'<use id="{i}"[^>]*/>',l,s)
    else: s=s.replace('<circle id="idol" ',l+'\n<circle id="idol" ')
open(p,'w').write(s)

# Best place, turn and size for the two one-way arrows: clearance (px) from red shape to ink edge.
import re,math
s=open('drawing.svg').read()
L={}
for m in re.finditer(r'<path id="((?:wall|ledge)-\d+)"[^>]*?d="([^"]+)"',s):
    L[m[1]]=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
def dens(p,st):
    o=[]
    for a,b in zip(p,p[1:]):
        n=max(1,int(math.dist(a,b)/st))
        o+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n+1)]
    return o
H=dens([(78,25.9),(54,11.4),(57,18),(57,21.4),(54.5,26),(50.5,32.4),(78,25.9)],2)
S=dens([(27.7,19.6),(40.6,19.2),(50,19.4)],3)+dens([(27.7,22.2),(40.6,22.6),(50,23.4)],3)
T=[(27.7,20.9)]
def run(ledge,box):
    x0,y0,x1,y1=box
    W=[p for i,q in L.items() if i!=ledge for p in dens(q,.7) if x0<p[0]<x1 and y0<p[1]<y1]
    E=dens(L[ledge],.7)
    def tf(P,X,Y,a,K):
        c,t=math.cos(math.radians(a)),math.sin(math.radians(a))
        return [(X+K*((u-44)*c-(v-21)*t),Y+K*((u-44)*t+(v-21)*c)) for u,v in P]
    d=lambda P,Q:min(math.dist(p,q) for p in P for q in Q)-1.5
    for K in (.4,.42,.45):
        best=[]
        for a in range(-110,-64,5):
            for X in range(x0+15,x1-15):
                for Y in range(y0+25,y1-25):
                    h=tf(H,X,Y,a,K)
                    hw=d(h[::2],W)
                    if hw<1: continue
                    he=d(h,E); hw=d(h,W)
                    if he<.5: continue
                    t=tf(T,X,Y,a,K)[0]
                    # tail south of the ledge: same side test by the crossing of tail-tip segment
                    tip=tf([(50,21)],X,Y,a,K)[0]
                    cr=[q for q in E if d([q],dens([t,tip],.5))<-.9]
                    if not cr: continue
                    te=d([t],E); sw=d(tf(S,X,Y,a,K),W)
                    best.append((round(min(hw,he,te,sw),2),K,X,Y,a,*[round(v,1) for v in(hw,he,te,sw)]))
        best.sort(reverse=True); print(ledge,'score K X Y turn | head-wall head-ledge tail-ledge shaft-wall'); [print('  ',b) for b in best[:5]]
run('ledge-30',(870,850,925,935)); run('ledge-31',(1122,850,1180,938))

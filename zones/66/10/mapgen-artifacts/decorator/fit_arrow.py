# clearance of a one-way arrow to walls and ledges: px from the arrow's outline to the lines' inked edge
import re,math,sys
s=open('drawing.svg').read()
L=[]
for m in re.finditer(r'<path[^>]*>',s):
    t=m.group(0)
    if 'data-layer="walls"' not in t: continue
    i=re.search(r'id="([^"]*)"',t).group(1); d=re.search(r' d="([^"]*)"',t).group(1)
    for sub in d.split('M')[1:]:
        n=list(map(float,re.findall(r'-?\d+\.?\d*',sub))); p=list(zip(n[::2],n[1::2]))
        L+= [(i,a,b) for a,b in zip(p,p[1:])]
L=[l for l in L if max(l[1][0],l[2][0])>1060 and any(x0<=(l[1][0]+l[2][0])/2<=x1 and y0<=(l[1][1]+l[2][1])/2<=y1 for x0,y0,x1,y1 in ((1205,1140,1290,1230),(1085,865,1145,925),(1150,1050,1215,1120)))]
T=[(27.7,19.6),(34.2,19.3),(40.6,19.2),(47.1,19.3),(53.5,19.6),(57,20),(54,11.4),(66,18.65),(78,25.9),(64,29.2),(50.5,32.4),(55,24.2),(47.1,23.1),(40.6,22.6),(34.2,22.3),(27.7,22.2)]
def pts(X,Y,K,r):
    c,q=math.cos(math.radians(r)),math.sin(math.radians(r)); o=[]
    for x,y in T:
        x=(x-44)*K;y=(y-21)*K;o.append((X+x*c-y*q,Y+x*q+y*c))
    return o
def ds(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];l=vx*vx+vy*vy
    t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/l)) if l else 0
    return math.hypot(p[0]-a[0]-t*vx,p[1]-a[1]-t*vy)
def near(P,skip=(),only=None):
    best={}
    for i,a,b in L:
        if i in skip or (only and i not in only): continue
        d=min(min(ds(p,a,b) for p in P),min(ds(q,P[k],P[(k+1)%len(P)]) for q in(a,b) for k in range(len(P))))-1.5
        best[i]=min(d,best.get(i,99))
    return sorted((round(v,1),k) for k,v in best.items())[:4]
if __name__=='__main__':
    def rep(n,X,Y,K,r,led):
        P=pts(X,Y,K,r);H=P[6:11]
        print(n,X,Y,K,r,'walls',near(P,(led,)),'head-ledge',near(H,only=(led,)),'tail-ledge',near([P[0],P[-1]],only=(led,)),'tip',[round(v,1) for v in P[8]],'tail',[round(v,1) for v in P[0]])
    rep('old',1247.5,1187,.65,-90,'ledge-t46d28')
    c=[]
    for K in(.4,.45):
      for r in range(-145,-85,5):
        for X in range(1240,1258):
          for Y in range(1174,1192):
            P=pts(X,Y,K,r);w=near(P,('ledge-t46d28',))[0][0]
            if w<2:continue
            # head north of ledge, tail south: sign test by crossing of shaft only
            h=near(P[6:11],only=('ledge-t46d28',))[0][0];t=near([P[0],P[-1]],only=('ledge-t46d28',))[0][0]
            if h<1 or t<1:continue
            def side(p):
                i,a,b=min((l for l in L if l[0]=='ledge-t46d28'),key=lambda l:ds(p,l[1],l[2]));return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
            if all(side(q)<0 for q in P[6:11]) and side(P[0])>0: c.append((round(min(w,h+1,t+1),1),K,r,X,Y,w,h,t))
    for k in(.4,.45):
        for x in sorted((q for q in c if q[1]==k),reverse=True)[:10]: print(x)
    for K in(.3,.35,.4):
        for X in(1117,1118,1119,1120): rep('ne',X,895,K,180,'ledge-ta1efb')
        for X in(1181,1182,1183,1184): rep('se',X,1087,K,180,'ledge-t131d6')

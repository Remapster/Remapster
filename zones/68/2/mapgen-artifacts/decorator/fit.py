import re,math
L={}
for m in re.finditer(r'<path [^>]*>',open('drawing.svg').read()):
    t=m[0]; i=re.search(r' id="([^"]+)"',t); d=re.search(r' d="([^"]+)"',t)
    if not i or 'rm-s-' not in t: continue
    for k,sub in enumerate(re.split(r'(?=M)',d[1])[1:]):
        p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)',sub)]
        if 'Z' in sub: p.append(p[0])
        L[i[1]+'#%d'%k]=p
def sd(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; n=dx*dx+dy*dy
    t=0 if n==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/n))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
head=[(78,25.9),(54,11.4),(57,21.4),(50.5,32.4),(78,25.9)]
tail=[(27.7,21),(60,22.4)]
def dens(ps):
    return [(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12) for a,b in zip(ps,ps[1:]) for i in range(13)]
def rep(X,Y,K,A):
    c,s=math.cos(math.radians(A)),math.sin(math.radians(A))
    f=lambda p:(X+K*((p[0]-44)*c-(p[1]-21)*s),Y+K*((p[0]-44)*s+(p[1]-21)*c))
    o=[]
    for nm,sh in(('head',head),('tail',tail)):
        pts=[f(p) for p in dens(sh)]
        r=sorted((min(sd(p,a,b) for p in pts for a,b in zip(l,l[1:])),i) for i,l in L.items())[:4]
        o.append(nm+' '+', '.join('%s %.1f'%(i,d) for d,i in r))
    print((X,Y,K,A),'tailend (%.0f,%.0f) tip (%.0f,%.0f)'%(*f((27.7,21)),*f((78,25.9))),*o,sep='\n   ')
if __name__=='__main__':
    print('== round')
    for a in [(1425.31,987.6,.5,-155),(1431,988,.4,-155),(1431,988,.45,-155),(1431,987,.4,-155),(1431,987,.4,-165),(1431,988,.4,-165)]: rep(*a)
    print('== 68-7')
    for a in [(1182,1251,.65,-90),(1182,1247,.65,-90),(1182,1247,.55,-90),(1183,1249,.5,-90),(1182,1248,.55,-95),(1182,1247,.6,-95)]: rep(*a)

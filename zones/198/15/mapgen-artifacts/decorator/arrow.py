import re,math
import xml.etree.ElementTree as ET
segs=[]
for e in ET.parse('drawing.svg').iter():
    c=e.get('class') or ''
    if not re.search('rm-s-(wall|step)',c): continue
    d=e.get('d') or e.get('points') or ''
    if re.search('[a-zBCQAHV]',d.replace('z','')): print('odd path',e.get('id'),d[:60])
    for sub in re.split('M',d):
        n=[float(v) for v in re.findall(r'-?[\d.]+',sub)]
        p=list(zip(n[::2],n[1::2]))
        if 'Z' in sub or 'z' in sub: p.append(p[0])
        segs+=[(a,b,e.get('id'),c) for a,b in zip(p,p[1:])]
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L)) if L else 0
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
P={'tail':(27.7,20.9),'tip':(78,25.9),'wingN':(54,11.4),'wingS':(50.5,32.4)}
for name,X,Y,K,r in[('north',1263.21,735.92,.4,1),('middle now',1390.38,926.85,.5,7),('middle 0.4',1390.38,926.85,.4,7),('south',1456.2,1119.6,.4,-1),('shelf',904,889.5,.35,90)]:
    for k,(u,v) in P.items():
        a=math.radians(r);x,y=(u-44)*K,(v-21)*K
        q=(X+x*math.cos(a)-y*math.sin(a),Y+x*math.sin(a)+y*math.cos(a))
        m=sorted((round(dist(q,s[0],s[1])-1.5,1),s[2]) for s in segs if 'wall' in s[3])
        print(name,k,[round(c,1) for c in q],m[0])

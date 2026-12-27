# steep faces inside the drawn floor: over 1.2 yalm between points 4 px apart, over 5 px from a drawn line
import subprocess,sys,os
from lxml import etree
from shapely.geometry import LineString,Point
from shapely.ops import unary_union
import re
b=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t=etree.parse(b+'/out/drawing.svg'); L=[]
for e in t.iter('{*}path'):
    if e.get('data-layer')in('walls','walls-hidden'):
        for s in e.get('d').split('M')[1:]:
            p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',s)]
            L.append(LineString(p+([p[0]] if 'Z' in s else [])))
W=unary_union(L)
def grid(trim,x0,y0,x1,y1):
    o=subprocess.run([b+'/mgpy',b+'/measure.py','grid',*map(str,(x0,y0,x1,y1)),'--trim',trim,'--step','2'],capture_output=True,text=True).stdout.splitlines()
    c=None;H={}
    for l in o:
        w=l.split()
        if w[:3]==['v','\\','u']: c=list(map(int,w[3:]))
        elif c and w and w[0].isdigit():
            for u,h in zip(c,w[1:]):
                if h!='-': H[u,int(w[0])]=float(h)
    return H
for trim,box in(('caves',(460,380,1130,1050)),('halls',(576,740,1476,1552))):
    H={}
    for x in range(box[0],box[2],80):
        for y in range(box[1],box[3],80): H.update(grid(trim,x,y,x+82,y+82))
    hit=[]
    for(u,v),h in H.items():
        for q in((u+4,v),(u,v+4)):
            if q in H and abs(H[q]-h)>1.2:
                m=Point((u+q[0])/2,(v+q[1])/2)
                if W.distance(m)>5: hit.append((u//16*16,v//16*16,round(abs(H[q]-h),1)))
    a={}
    for x,y,k in hit: n,mx=a.get((x,y),(0,0)); a[x,y]=(n+1,max(mx,k))
    print(trim,len(H),'points'); [print(' ',k,v) for k,v in sorted(a.items()) if v[0]>3]
    # flood: neighbours 2 px apart, at most `lim` yalm between them
    for lim in (0.7,0.9):
        seen=set(); comps=[]
        for s in H:
            if s in seen: continue
            seen.add(s); st=[s]; c=[]
            while st:
                p=st.pop(); c.append(p)
                for q in((p[0]+2,p[1]),(p[0]-2,p[1]),(p[0],p[1]+2),(p[0],p[1]-2)):
                    if q in H and q not in seen and abs(H[q]-H[p])<=lim: seen.add(q); st.append(q)
            if len(c)>60: comps.append(c)
        print('flood',trim,lim)
        for c in sorted(comps,key=len,reverse=True)[:14]:
            xs=[p[0] for p in c]; ys=[p[1] for p in c]; hs=[H[p] for p in c]
            print('  n',len(c),'box',min(xs),min(ys),max(xs),max(ys),'h',min(hs),max(hs))

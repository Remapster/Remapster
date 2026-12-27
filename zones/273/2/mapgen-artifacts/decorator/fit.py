import re, math, numpy as np
from shapely.geometry import LineString, Polygon
from shapely.affinity import affine_transform
from shapely.ops import unary_union
s=open('drawing.svg').read()
W={}
for m in re.finditer(r'<path id="(wall-\d+)"[^>]* d="([^"]*)"',s):
    ls=[]
    for sub in re.split(r'(?=M)',m[2]):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(p)<2: continue
        if 'Z' in sub: p.append(p[0])
        ls.append(LineString(p))
    W[m[1]]=unary_union(ls)
stem=LineString([(7.7,26),(27,21.7),(46.5,19.4),(66,18.9),(86,20.4)]).buffer(2.4)
head=Polygon([(104,24),(80,9.5),(84,17),(83,19.5),(76.5,30.5)])
edges={'wall-24':[(1008,982),(1009,987),(1015,994),(1023,1000),(1031,1003)],
 'wall-25':[(903,1110),(901,1117),(895,1123),(888,1129),(881,1132)],
 'wall-26':[(1096,1111),(1094,1117),(1087,1124),(1080,1130),(1074,1132)]}
R={'wall-24':[(180,75),(90,75)],'wall-25':[(90,75),(0,75)],'wall-26':[(90,75),(0,75)]}
R={'wall-24':(60,210),'wall-25':(-30,120),'wall-26':(-30,120)}
def T(g,k,a,x,y,mir):
    c,n=math.cos(math.radians(a))*k,math.sin(math.radians(a))*k
    f=-1 if mir else 1   # mirrored across its own axis
    return affine_transform(g,[c,-n*f,n,c*f, x-c*44+n*f*21, y-n*44-c*f*21])
for w,e in edges.items():
    E=LineString(e); others=unary_union([g for i,g in W.items() if i!=w])
    for k in (1,.9,.75,.6,.5):
        best=[]
        for a in range(R[w][0],R[w][1]+1,3):
          for mir in (0,1):
            for t in np.linspace(.2,.8,9):
              q=E.interpolate(t,normalized=True)
              for sl in range(-24,25,4):   # slide along the arrow, scaled
                x=q.x+math.cos(math.radians(a))*sl*k; y=q.y+math.sin(math.radians(a))*sl*k
                h=T(head,k,a,x,y,mir); 
                dh=min(h.distance(others),h.distance(E))
                if dh<=0.1 and best and best[0][0]>.1: continue
                st=T(stem,k,a,x,y,mir); ds=st.distance(others)
                if not st.intersects(E): continue
                c=min(dh,ds)-1.5
                best.append((round(c,1),a,mir,round(x),round(y),sl))
          best=sorted(best,reverse=True)[:60]
        print(w,k,best[:4], [b for b in best if b[5]==0][:1])
print('fine')
for w,rs in (('wall-26',((78,100),(-14,14))),('wall-25',((84,104),)),('wall-24',((84,102),))):
  E=LineString(edges[w]); o=unary_union([g for i,g in W.items() if i!=w])
  b=[]
  x0,y0,x1,y1=E.bounds
  for lo,hi in rs:
   for a in range(lo,hi+1):
    v=lo>50
    for mir in (0,1):
     for x in (range(int(x0),int(x1)+1) if v else range(int(x0)-26,int(x1)+24)):
      for y in (range(int(y0)-26,int(y1)+24) if v else range(int(y0),int(y1)+1)):
       h=T(head,1,a,x,y,mir); d=min(h.distance(o),h.distance(E))
       if d<.5: continue
       st=T(stem,1,a,x,y,mir)
       if not st.intersects(E): continue
       i=st.intersection(E).centroid
       c=round(min(d,st.distance(o))-1.5,2)
       if c<-1.2: continue
       b.append((c,a,mir,x,y,round(math.hypot(x-i.x,y-i.y),0)))
  b.sort(key=lambda r:(-r[0],r[5])); print(w,b[:5]); print('   on edge',[r for r in b if r[5]<=8][:3])

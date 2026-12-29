import re,sys,math,collections
s=open(sys.argv[1]).read()
body=re.search(r'<g id="parradamo-tor"[^>]*>(.*?)</g>',s,re.S)[1]
fr=collections.Counter();L=[];T=[];tot=0
for d in re.findall(r' d="([^"]+)"',body):
  for z in d.split('M')[1:]:
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)]
    for x,y in p: fr[round(x%1,2)]+=1
    n=len(p);tot+=n
    for i in range(n):
      a,b,c=p[i-1],p[i],p[(i+1)%n];L.append(math.dist(a,b))
      t=math.degrees(math.atan2(c[1]-b[1],c[0]-b[0])-math.atan2(b[1]-a[1],b[0]-a[0]));T.append(abs((t+180)%360-180))
L.sort();T.sort();print('points',tot,'len med',L[tot//2],'p10',L[tot//10],'turn med',T[tot//2],'over40',sum(t>40 for t in T)/tot,'over90',sum(t>90 for t in T)/tot);print(sorted(fr.items()))

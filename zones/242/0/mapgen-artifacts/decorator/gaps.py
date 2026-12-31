import re,math
s=open('out/decor.svg').read();m=open('preview/map.svg').read()
L={int(i):list(map(int,v)) for i,*v in re.findall(r'id="stair-(\d+)"[^>]*M(\d+),(\d+) L(\d+),(\d+)',s)}
H={int(i) for i in re.findall(r'id="stair-(\d+)\.half',m)}
r=[]
for i in sorted(L)[:-1]:
    a,b=L[i],L[i+1]
    mid=math.dist(((a[0]+a[2])/2,(a[1]+a[3])/2),((b[0]+b[2])/2,(b[1]+b[3])/2))
    r.append((round(mid,2),i in H,round(math.dist(a[:2],b[:2]),1),round(math.dist(a[2:],b[2:]),1)))
r.sort()
print(len(H),'halves');print(*r,sep='\n')

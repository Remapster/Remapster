import re,heapq
G={}
for l in open('scratch/grid.txt'):
    p,f=l.strip().split('|');x,y=map(int,p.split(','))
    G[x,y]=[float(a) for a,b in re.findall(r'([\d.]+) (L\d)',f)]
for name,xs,ys,s,t in [('J-6',range(1239,1253),range(768,787),768,786),('J-7',range(1303,1324),range(830,851),830,850)]:
    print(name); print('     '+' '.join('%5d'%x for x in xs))
    for y in ys: print(y,' '.join('%5s'%(max(G.get((x,y),[]) ,default='') ) for x in xs))
    for a,b in ((s,t),(t,s)):
        q=[(0,x,a,h) for x in xs for h in G.get((x,a),[])];seen=set();res=None
        while q:
            c,x,y,h=heapq.heappop(q)
            if (x,y,h) in seen: continue
            seen.add((x,y,h))
            if y==b: res=(c,x,h);break
            for dx in(-1,0,1):
                for dy in(-1,0,1):
                    for k in G.get((x+dx,y+dy),[]): heapq.heappush(q,(max(c,k-h),x+dx,y+dy,k))
        print('from y',a,'to y',b,'smallest greatest climb per px step:',res)

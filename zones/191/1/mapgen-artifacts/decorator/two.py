exec(open('scratch/run.py').read().split("best=[]")[0])
import numpy as np
R=T['remark']
for n,led in (('ne','ledge-1'),('mid','ledge-2'),('east','ledge-3')):
  L=W[led]; a0=R[n][3]
  for K in (.5,.475,.45,.425,.4):
    c=[]
    for s in np.arange(3,L.length-3,1):
      q=L.interpolate(s)
      for al in range(-4,5,2):
        for a in range(a0-24,a0+25,3):
          X=q.x+al*math.cos(math.radians(a));Y=q.y+al*math.sin(math.radians(a))
          g=place('two',X-56*K,Y-20*K,112*K,a,X,Y)
          gd=g.distance(G[n])
          if gd<.8: continue
          wd=dist(g,(led,))[0][0]
          c.append((min(wd,gd+1),round(wd,1),round(gd,1),round(X,1),round(Y,1),a,al))
    c.sort(reverse=True)
    print(n,K,c[:2])
    ok=[x for x in c if x[1]>=1.9 and x[2]>=.95]
    ok.sort(key=lambda x:math.hypot(x[3]-R[n][4],x[4]-R[n][5])+abs(x[5]-a0)/3+abs(x[6])/2); print('   ',ok[:2])

exec(open('scratch/exact.py').read())
G=dict(ne=gey(1289.8,420.4),mid=gey(1062.8,1125.9),east=gey(1188.8,1063.4))
T={'now':dict(ne=(1281.46,416.7,50.4,96,1306.66,425.7),mid=(1040.03,1116.36,56,28,1068.03,1126.36),east=(1168.14,1052.72,50.4,12,1193.34,1061.72)),
'remark':dict(ne=(1280,422,56,96,1308,432),mid=(1046,1115,56,28,1074,1125),east=(1167,1049,56,12,1195,1059))}
for t,v in T.items():
  for n,p in v.items():
    g=place('two',*p); print(t,n,'geyser',round(g.distance(G[n]),1),dist(g),'crosses',[i for i,l in W.items() if 'ledge' in i and l.intersects(g)])
for n in G: print('geyser',n,dist(G[n]))
def one(X,Y,K,a): return place('one',X-44*K,Y-21*K,112*K,a,X,Y)
print('sw now',dist(one(809.76,1512.33,1,16),('ledge-5',)),'west',dist(one(626.17,1299.05,1,-8),('ledge-4',)))
best=[]
L=W['ledge-5']
for K in (1,.95,.9,.85,.8,.75,.7):
  r=[]
  for s in range(3,int(L.length)-2):
    q=L.interpolate(s)
    for along in range(-4,7,2):
     for a in range(-10,40,2):
      X=q.x+along*math.cos(math.radians(a));Y=q.y+along*math.sin(math.radians(a))
      g=one(X,Y,K,a); d=dist(g,('ledge-5',))[0]
      r.append((d[0],round(X,1),round(Y,1),a,K,d[1]))
  r.sort(reverse=True);print(r[:2])
  near=[x for x in r if x[0]>=2]; near.sort(key=lambda x:abs(x[3]-16)/2+math.hypot(x[1]-809.76,x[2]-1512.33)); print('  min move',near[:2])

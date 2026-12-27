import subprocess,math
def at(pts):
    o=subprocess.run(['./mgpy','measure.py','at']+[str(round(v,2)) for p in pts for v in p],capture_output=True,text=True).stdout
    return [float(l.split()[2]) if l.split()[2][-1].isdigit() else None for l in o.splitlines()[1:] if len(l.split())==3]
N=[(902,1247),(905,1251),(910,1257),(916,1259),(920,1264),(930,1267),(937,1263),(941,1256),(947,1249),(948,1242),(945,1235),(940,1231),(935,1227),(931,1223),(928,1219)]
S=[(900,1307),(906,1303),(912,1298),(918,1293),(928,1292),(934,1298),(941,1301),(947,1309),(945,1318),(939,1325),(936,1331),(931,1335),(928,1339)]
for n,L in(('N',N),('S',S)):
  for a,b in zip(L,L[1:]):
    d=math.dist(a,b); nx,ny=(b[1]-a[1])/d,-(b[0]-a[0])/d
    for t in (0,.5):
      m=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
      h=at([(m[0]+nx*k,m[1]+ny*k) for k in range(-6,7)])
      f=[(abs(h[i]-h[i+3]),i-6+1.5) for i in range(10) if h[i] is not None and h[i+3] is not None]
      print(n,tuple(round(v,1) for v in m),'fall in 3 px %.1f at offset %.1f'%max(f) if f else '',' '.join(str(x) for x in h))

# width of each shelf square to the wall, from the height grid
import subprocess,math,re
W=[(887,1267),(893,1260),(902,1245),(908,1227),(915,1212),(919,1195),(931,1175),(933,1166)]
for a,b in zip(W,W[1:]):
  L=math.dist(a,b);dx,dy=(b[0]-a[0])/L,(b[1]-a[1])/L;n=(dy,-dx) if dy<0 else (-dy,dx)
  n=(dy,-dx)
  if n[0]>0:n=(-n[0],-n[1])
  for t in (.25,.75):
    p=(a[0]+t*L*dx,a[1]+t*L*dy);q=(p[0]+26*n[0],p[1]+26*n[1])
    o=subprocess.run(['./mgpy','measure.py','line']+[str(round(v,1)) for v in p+q],capture_output=True,text=True).stdout
    print('wall',[round(v) for v in p]);print('\n'.join(l for l in o.splitlines()[1:]))

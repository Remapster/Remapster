import subprocess
def at(pts):
    o=subprocess.run(['./mgpy','measure.py','at']+[str(round(v,2)) for p in pts for v in p],capture_output=True,text=True).stdout
    return [l.split()[2] for l in o.splitlines()[1:] if len(l.split())==3]
for n,a,b in [('N west along wall',(925,1243),(898,1249)),('N west2',(916,1250),(894,1256)),('N east',(925,1247),(955,1247)),('N south',(925,1248),(925,1270)),('N north end',(930,1240),(936,1212)),('S west',(925,1314),(895,1306)),('S east',(928,1318),(958,1318)),('S north',(925,1312),(925,1288)),('S south',(926,1318),(931,1345)),('tunnel ledge',(1050,1120),(1062,1112))]:
    d=((a[0]-b[0])**2+(a[1]-b[1])**2)**.5; k=int(d/.8)
    print(n,'step .5 yalm:',' '.join(at([(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for i in range(k+1)])))

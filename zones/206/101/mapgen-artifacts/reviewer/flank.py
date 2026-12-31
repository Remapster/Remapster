import math,subprocess
# flight beside each pier side: pier axis from the centre (1088,1004); offset grows with the pier's half width
C=(1088,1004)
for ax in (0,60,120,180,240,300):
  a=math.radians(ax); ux,uy=math.sin(a),-math.cos(a)
  for s in (-1,1):
    px,py=-uy*s,ux*s
    for name,r0,r1 in (('lower',200,284),('upper',318,345)):
      best=None
      for off in range(-2,60,3):
        hw=lambda r:24+(r-168)*12/250+off
        p=[C[0]+ux*r0+px*hw(r0),C[1]+uy*r0+py*hw(r0),C[0]+ux*r1+px*hw(r1),C[1]+uy*r1+py*hw(r1)]
        o=subprocess.run(['./mgpy','measure.py','line',*[f'{v:.1f}' for v in p],'--trim','stands','--climb','0.7'],capture_output=True,text=True).stdout
        n=sum('step at' in l for l in o.splitlines())
        best=(best or [])+[(off,n)]
      print(ax,'side',s,name,' '.join(f'{o}:{n}' for o,n in best),flush=True)

import subprocess,json,sys
# highest of L0/L1 per point, floor-ish -3..1.9 = '.', rock '#', deep 'v', none ' '
for b in [(1180,1004,1204,1022),(1478,1096,1494,1120),(1452,1056,1470,1076),(1520,1058,1540,1074),(926,1004,944,1022),(926,1188,946,1204)]:
  out=subprocess.check_output(['./mgpy','measure.py','grid',*map(str,b),'--step','1','--trim','L0,L1'],text=True).split('\ntrim ')
  T=[[l.split() for l in o.splitlines()[2:] if l.strip()] for o in out]
  print(b,'x from',b[0])
  for r0,r1 in zip(*T):
    c=''
    for a,q in zip(r0[1:],r1[1:]):
      v=[float(z) for z in(a,q) if z!='-']
      v=[z for z in v]
      c+=' ' if not v else '.' if any(-3<z<0.2 for z in v) else '#' if max(v)>=0.2 else 'v'
    print(r0[0],c+'|')

import subprocess,math,re
C=(1013.5,882)
for k in range(6):
  a=math.radians(-90+60*k); d=(math.cos(a),math.sin(a)); t=(-d[1],d[0])
  for s in (-1,1):
    o=[]
    for off in (32,35,38,41,44):
      p=[C[i]+d[i]*170+t[i]*s*off for i in (0,1)]; q=[C[i]+d[i]*292+t[i]*s*off for i in (0,1)]
      r=subprocess.run(['./mgpy','measure.py','line']+['%.1f'%v for v in p+q]+['--climb','0.3'],capture_output=True,text=True).stdout
      st=[(math.hypot(float(m[1])-p[0],float(m[2])-p[1])+170,round(float(m[4])-float(m[3]),1)) for m in re.finditer(r'step at \(([\d.]+), ([\d.]+)\): ([\d.]+) -> ([\d.]+)',r)]
      big=[ (round(x),y) for x,y in st if abs(y)>.95]
      o.append((off,len(st),big))
    print(k,s); [print('   ',x) for x in o]

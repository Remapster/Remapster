import re,subprocess,math
for cx,cy in((144,160),(304,416)):
  pts=[];lab=[]
  for r in(10,11.3,12.5,13.5):
    for a in range(0,360,30):
      pts+=[f'{cx+r*math.sin(math.radians(a)):.1f}',f'{cy-r*math.cos(math.radians(a)):.1f}'];lab.append((r,a))
  subprocess.run(['./mg','extract','probe','160/1','--trim','caves','--r','0.4','--at',*pts],capture_output=True)
  t=open('scratch/probe.txt').read().split('probe 160/1')[1:]
  print(cx,cy)
  for l,b in zip(lab,t):
    s=sorted({float(x) for x in re.findall(r'main \| \d \| (-?[\d.]+)',b) if float(x)<0})
    print(l,s)

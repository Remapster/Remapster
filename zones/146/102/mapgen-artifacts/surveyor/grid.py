import re,subprocess,sys
A={'west':(range(156,184),range(158,182)),'NE':(range(142,163),range(300,324)),'strip':(range(281,290),range(286,304)),'J13':(range(384,411),range(300,326))}
for n,(ys,xs) in A.items():
  g={};pts=[str(v) for y in ys for x in xs for v in (x,y)]
  for i in range(0,len(pts),400):
    o=subprocess.run(['./mg','extract','probe','146/102','--trim','canyon','--at',*pts[i:i+400]],capture_output=True,text=True).stdout
    for l in o.splitlines():
      m=re.match(r'(\d+) (\d+) \|.*\| h (-?[\d.]+), (\S+) (\S+)',l)
      if m: g[int(m[1]),int(m[2])]=(float(m[3]),'*' if 'gid' in m[5] else ' ')
  print(n,'(height+118; * = plant)');print('    ',*['%5d'%x for x in xs])
  for y in ys: print(y,*[('%4.1f'%(g[x,y][0]+118)+g[x,y][1]) if (x,y) in g else '  -  ' for x in xs])

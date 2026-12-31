import subprocess
# name, high end, low end pairs: inside the shelf -> chamber floor
S={'gap ledge-1/2':[(x,708+(x-1050)*.5,x-6,732+(x-1050)*.4) for x in range(1052,1080,4)],
'south of ledge-8':[(1216,y,1192,y) for y in range(780,816,4)],
'north of ledge-7':[(1216,y,1192,y) for y in range(842,864,3)],
'north of ledge-4':[(964,y,990,y) for y in range(842,866,4)],
'south of ledge-4':[(956,y-4,980,y+6) for y in range(938,956,4)],
'west of ledge-5':[(x,966,x,940) for x in range(990,1014,4)],
'west of ledge-6':[(x,958,x,932) for x in range(1096,1122,4)]}
for n,L in S.items():
  print(n)
  for l in L:
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,l),'--n','13'],capture_output=True,text=True)
    print('  ',l,' '.join(q.split()[-2] for q in o.stdout.splitlines()[2:]))

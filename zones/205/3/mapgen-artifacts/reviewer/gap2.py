import subprocess
S={'east of ledge-9':[(x,1086,x,1110) for x in range(780,816,3)],
'west of ledge-10':[(x,1086,x,1110) for x in range(842,866,3)],
'north of ledge-12':[(706,y,730,y) for y in range(1226,1250,3)],
'north of ledge-16':[(958,y,934,y) for y in range(1112,1140,3)],
'west of ledge-13':[(x,1348,x,1322) for x in range(732,756,3)],
'north of ledge-14':[(834,y,810,y) for y in range(1236,1274,3)],
'ledge-15 west':[(x,1222,x,1196) for x in range(842,884,4)],
'ledge-15 east':[(x,1220,x,1194) for x in range(912,944,3)]}
for n,L in S.items():
  print(n)
  for l in L:
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,l),'--n','13'],capture_output=True,text=True)
    print('  ',l,' '.join(q.split()[-2] for q in o.stdout.splitlines()[2:]))

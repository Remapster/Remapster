import sys
v=sys.argv[1]
s=open('scratch/base.svg').read()
old='M1560,1129 L1430,1050 L1377,985 L1360,926 L1364,918'; end='L2048,2048 L2048,1299 Z'
assert s.count(old)==1 and s.count(end)==1
o={'a':('M1420,940 L1360,926 L1364,918','L2048,2048 L2048,940 Z'),
   'b':('M1480,1000 L1420,955 L1360,926 L1364,918','L2048,2048 L2048,1200 Z'),
   'c':('M1440,905 L1400,916 L1360,926 L1364,918','L2048,2048 L2048,860 Z')}[v]
open('out/decor.svg','w').write(s.replace(old,o[0]).replace(end,o[1]))

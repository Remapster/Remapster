s=open('scratch/base.svg').read()
ext=[(1346,925),(1339,937),(1342,953),(1350,960),(1363,962),(1361,968),(1350,978),(1351,985),(1358,997),(1371,1006),(1384,1008)]
f=lambda p:' '.join(f'L{x},{y}' for x,y in p)
old='M1560,1129 L1430,1050 L1377,985 L1360,926 L1364,918'; line='L1364,918 L1359,926"/>'
assert s.count(old)==1 and s.count(line)==1
s=s.replace(old,'M1560,1129 L1470,1075 L1412,1022 '+f(ext[::-1])+' L1359,926 L1364,918')
s=s.replace(line,'L1364,918 L1359,926 '+f(ext)+'"/>')
open('out/decor.svg','w').write(s)

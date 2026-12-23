import sys
sys.path.insert(0,'.')
import measure
for n,b in (('l1',(983,1266,997,1278)),('l2',(1252,1490,1268,1504))):
    f,k,o=measure.heights('ground',*b)
    print(n,b,'half px')
    for i,r in enumerate(f): print('%.1f'%(b[1]+i/2),' '.join('%4.1f'%x for x in r))

import sys,re;sys.path.insert(0,'scratch')
from fit3 import *
L=dict(zip('1234567',['ledge-1','ledge-2','ledge-3','ledge-4','ledge-5','ledge-13','ledge-14']))
for i,w,r,x,y in re.findall(r'id="one-way-(\d)".*? width="([\d.]+)".*?rotate\((\S+) (\S+) (\S+)\)',open('out/decor.svg').read()):
    print(i,x,y,ev(L[i],float(x),float(y),float(r),float(w)/112))

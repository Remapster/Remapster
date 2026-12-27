s=open('scratch/build.py').read()
a=s.index('side=[');b=s.index('\n',a)
s=s[:a]+'side=[(816,925),(823,932),(823,942),(832,951),(853,953),(853,966),(838,981),(825,981),(823,960),(814,951),(804,951),(797,944)]'+s[b:]
open('scratch/build.py','w').write(s)

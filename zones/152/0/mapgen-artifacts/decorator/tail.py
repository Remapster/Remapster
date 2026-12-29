import re
src=open('scratch/r0.py').read()
main=eval(re.search(r'main=(\[.*\])',src)[1])
i=main.index((531,535)); main[i:i+4]=[(530,530),(524,568),(508,582),(486,566)]
ns={}; exec(src[src.index('def soft'):src.index('main=')],ns)
s=open('out/decor.svg').read()
s=re.sub(r'(<path id="dark-ground" [^>]*? d=")[^"]*',lambda m:m[1]+ns['soft'](main),s)
open('out/decor.svg','w').write(s)

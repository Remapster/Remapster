s=open('scratch/build.py').read()
s=s.replace("cuts={'exit'","""for c in ((989,1249),(981,1353)):
    k=[p for p in rings[0] if abs(p[0]-c[0])<=3 and abs(p[1]-c[1])<=5]; print('kink',k)
    for p in k: rings[0].remove(p)
cuts={'exit'""",1)
open('scratch/build.py','w').write(s)

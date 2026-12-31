import re
s=open('scratch/gen.py').read()
i=s.index("G['hall'].append(P('step.ring'");j=s.index("\n",i)
s=s[:i]+"G['hall'].append(P('step.ring','rm-s-stair','stairs',' '.join(arc2(320,a,b) for a,b in((27.5,62),(77.5,105.5),(121,132.5),(137,159),(201,223),(227.5,239),(254.5,266),(274,332.5)))))"+s[j:]
open('scratch/gen.py','w').write(s)

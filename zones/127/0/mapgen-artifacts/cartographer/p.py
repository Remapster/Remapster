f='scratch/draw.py';t=open(f).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("tunN_n=s(part(a,(859,921),(806,920)))","tunN_n=P('859,921 845,920 822,923 806,920')")
r("tunS_n=s(P('805,1051')+part(b,(797,1053),(797,1053))+part(b,(790,1055),(733,1045)))","tunS_n=P('805,1051 788,1054 774,1050 755,1051 733,1045')")
r("a=T['wall-t16f01'];","T['wall-tee0e1'].remove((1563,1167)); T['wall-tee0e1'].remove((1559,1166))\na=[q for q in T['wall-t16f01'] if q not in P('557,966 554,970 554,973 551,976')];") 
r("def P(t)","def P_(t)"); r("import re,math\n","import re,math\ndef P(t): return [tuple(map(int,q.split(','))) for q in t.split()]\n")
r("998,1040 1006,1041","998,1040 1005,1041 1012,1039")
open(f,'w').write(t)

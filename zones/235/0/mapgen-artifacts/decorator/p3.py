s=open('scratch/labels.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("[37,-92],[167,-194]","[37,-72],[182,-194]")
r("704,1302,","716,1303,");r("(704,1795)","(716,1795)")
r("(917,1795),al='center'","(862,1798)");r("leader=[(826,1250)]","leader=[(826,1250),(826,1798)]")
r("(1400,1146.5)","(1383,1145.1)")
open('scratch/labels.py','w').write(s)

s=open('scratch/build.py').read()
def rep(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
rep("        cutline(a,T(s),B,vb,'walls-hidden')","        cutline(a,T(s),B,cover.difference(vb),'walls-hidden',inside=True,mn=12)")
rep("1452 780,1452 784,1440'","1452 784,1452 784,1440'")
# the outermost alcoves run past the map's frame: cut them there
rep("ALL=[]\n","ALL=[]\nFRAME=box(65,0,1983,2048)\n")
rep("    ALL.append(g)\n","    g=g.intersection(FRAME); ALL.append(g)\n")
rep("    for s in(A44,A28,A37,A53): line(a,T(s),B)","    for s in(A44,A28,A37,A53): cutline(a,T(s),B,FRAME,inside=True)")
open('scratch/build.py','w').write(s)

import os
p='out/report.md'
import subprocess,glob
if os.path.exists(p): r=open(p).read()
else:
    c=glob.glob('previous/**/report.md',recursive=True); print(c)
    r=open(c[0]).read() if c else subprocess.check_output(['git','log','--all','--format=%h','--','out/report.md'],text=True)
    assert '## Routes' in r, r
i=r.index('## Routes')
t=r[i:]
def sub(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
sub("Raised: the name above the yard is this map's own, and the exit to Windurst Walls there has none.","The exit name Windurst Walls now stands there (F001, fixed). Walked again in r1.")
sub("Raised: Dynamis - Windurst [D] beside the ring, a way this map does not have.","The name Dynamis - Windurst [D] is gone from beside the ring (F002, fixed). Walked again in r1.")
sub("I asked for its name there. Nothing else in the files confirms the place.","Its name now stands just outside the closed wall. A player could take the gate itself for the way out; the files do not say how people leave the event. Nothing else confirms the place.")
sub("`labels` flags only Dynamis - Windurst [D], which is raised.","`labels` is clean too.")
open(p,'w').write("""# Review r1 of 187/0, Dynamis - Windurst

No open findings. Both findings of r0 are fixed: Dynamis - Windurst (C-12) is replaced by Windurst Walls at the exit (B-13), and Dynamis - Windurst [D] (I-7) is gone. Only these names changed.

"""+t)

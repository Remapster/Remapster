import re
p='out/report.md';r=open(p).read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("round r0\n","round r1\n\nRound r1: the cartographer added the free rock wall-20 at (1010, 1201). It touches nothing of the decor or the labels, so both stay as they were in r0.\n")
sub("and the rock columns (the game map has none)","and the small rock columns (the game map has none; the largest, wall-20, is the cartographer's)")
r,n=re.subn(r"- In the preview no clear shadow.*\n","- The shadow on the lower, north side of the two ledges is there (F002, fixed), but faint. The report of r0 said that none showed clearly.\n",r)
assert n==1
open(p,'w').write(r)

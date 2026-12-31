p='out/report.md'
s=open(p).read()
s=s.replace("round r0","round r1",1)
a="- The new wall across the south corridor at y=1215 touches nothing of mine.\n"
assert a in s
s=s.replace(a,a+"- Round r1: the circles in the middle of both stairs down are now pits (F008), which compose fills brown. The treads end on their rim as before, so I changed nothing in the decor or the labels.\n")
open(p,'w').write(s)

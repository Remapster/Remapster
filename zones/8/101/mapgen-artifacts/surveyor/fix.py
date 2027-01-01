p="out/handoff.json";s=open(p).read()
a="the south-west tube is open at its end."
assert a in s
s=s.replace(a,"the south-west tube is cut off open at its end, the south-east one ends at a rock wall.")
open(p,"w").write(s)
p="out/report.md";s=open(p).read()
a="Whether their ends are drawn open or closed is not settled here."
assert a in s
s=s.replace(a,"The south-east one ends at a rock wall. The south-west one is cut off open, and whether its end is drawn open or closed is not settled here.")
open(p,"w").write(s)

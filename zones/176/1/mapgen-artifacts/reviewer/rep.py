p='out/report.md'; s=open(p).read()
a="The data flags water in several shallow dips, the game map shows plain ground. I agree with leaving it out."
assert a in s
s=s.replace(a,"The data flags water in several shallow dips and has no walked floor on them. The largest covers much of the south-east chamber, right before door _4w5, so people must cross it to get to 176/2. The game map shows plain ground, and the 3D view shows gravel about 1 yalm down at most. It may be shallow water in the game. I agree with plain floor; somebody who knows the place could confirm it.")
open(p,'w').write(s)

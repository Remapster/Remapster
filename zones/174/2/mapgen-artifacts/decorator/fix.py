p='out/handoff.json';s=open(p,encoding='utf-8').read()
a="The seven large boulders on the sand are not on the game map either and are left out."
assert a in s
open(p,'w',encoding='utf-8').write(s.replace(a,"The six large boulders that stand free on the sand are not on the game map either and are left out. The seventh, at (884, 1160), is part of the wall line."))
p='out/report.md';s=open(p,encoding='utf-8').read()
i=s.index("- The seven large boulders")
s=s[:i]+"- The six large boulders that stand free on the sand are left out, as on the game map.\n\n## Round r1\n\nThe floorplan changed at door _4u0 and at three shoulders of rock. Nothing of the decor or the label is near them, so both stay as they were. The seventh boulder, at (884, 1160), is now in the wall line, which settles what was unsure about it in r0.\n"
open(p,'w',encoding='utf-8').write(s)

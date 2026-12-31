f='out/report.md'; s=open(f).read()
a="I did not go through them one by one this time; the first 14 in its list are the tops of the arches at the chamber mouths."
assert a in s
s=s.replace(a,"By their places and heights, 19 are the tops of the arches at the chamber mouths; the others are edges at the pillars, the narrow ledges and the east and west walls of the great hall, and the steps of the platform in the west hall. None is new ground, so nothing was added.")
open(f,'w').write(s)

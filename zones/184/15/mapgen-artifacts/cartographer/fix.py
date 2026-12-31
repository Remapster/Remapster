p='out/report.md'; s=open(p).read()
a="behind the west door: all follow from the remarks."
assert a in s
open(p,'w').write(s.replace(a,"behind the west door: these follow from the remarks. The few low ones along the other bends are the foot of the leaning wall."))

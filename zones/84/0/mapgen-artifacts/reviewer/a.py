p='out/report.md'; s=open(p).read()
s=s.replace("\n- labels and leaders:","\n- drops: the tallest without a line are at the ramps and gates of the fort in K-8 and K-9 and at the mounds, where none is wanted; the same as in the last review.\n- labels and leaders:",1)
open(p,'w').write(s)

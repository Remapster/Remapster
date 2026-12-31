p='out/report.md';s=open(p).read()
i=s.index("- The shelf in the small cave (H-8)")
s=s[:i]+"- The shelf in the small cave (H-8), left without a ledge. Measured again on three lines: a gentle slope in the middle, steps of about 1.7 and 2.4 yalms near its two ends. It is under 10 px wide there, so W-05 asks for no line.\n"
open(p,'w').write(s)

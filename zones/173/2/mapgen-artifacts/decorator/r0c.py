p='out/report.md'; s=open(p).read()
i=s.index('- The drops from the galleries')
s=s[:i]+"""- The drops from the galleries (4 to 6 yalms) and the north shelf (3.6 yalms) have no red arrows, as before. stops.geojson lists them as drops with a way back up for each, but does not say whether that way is in the same hall, which is what E-09 asks for. No remark or finding names them, so I left them; the reviewer may want to look.
"""
open(p,'w').write(s)

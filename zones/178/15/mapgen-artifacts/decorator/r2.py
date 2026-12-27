import re
p="out/report.md"; s=open(p).read()
i=s.index("## This round"); j=s.index("## Drawn")
s=s[:i].replace(", r1",", r2")+"""## This round
- No findings and no remarks. F003 (the arrow to The Celestial Nexus) was settled in the last review.
- **New floorplan:** the line at the top of the spiral ramp is back (F004, the cartographer's). It touches nothing of mine, so the decor and the label are unchanged.

"""+s[j:]
open(p,"w").write(s)

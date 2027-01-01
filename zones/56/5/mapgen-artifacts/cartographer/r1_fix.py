p='out/report.md'; t=open(p).read()
a="Those in the arena were looked at again in the list: small rocks, wreckage and the rim of the pits for the most part. Those elsewhere were not."
assert a in t
open(p,'w').write(t.replace(a,"In the arena I read through the list and measured the places near the six ledges: small rocks. The others were not looked at again."))

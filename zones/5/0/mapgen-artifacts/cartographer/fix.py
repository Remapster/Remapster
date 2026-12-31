p='out/report.md'; s=open(p).read()
x="It is open as F007, for compose."
assert s.count(x)==1
s=s.replace(x,"F007 counts this as fixed in the last review, but my own preview shows the hard edge again, at about x 710 and y 1205, with the old drawing as well as the new one. So this round did not cause it. Please look at it on the finished map.")
open(p,'w').write(s)

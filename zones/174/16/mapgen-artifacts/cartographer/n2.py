p='out/report.md';s=open(p).read()
a="- The four narrow slots"
assert s.count(a)==1
s=s.replace(a,"- The low shelf at (848, 1044), F-8: at most about 2 yalm high, joined to the wall with a gentle slope up from the south, and the game map runs its wall behind it. It is up to 18 px wide, so an editor may want a ledge there (W-05).\n"+a)
open(p,'w').write(s)

p='out/report.md'; s=open(p).read()
a="and the walkable floor in the data has no gap there, so it is left as it is."
assert a in s
s=s.replace(a,"so it is left as it is. The walkable floor in the data has no gap there, but it has none at the solid columns either, so it does not tell whether people can pass.")
open(p,'w').write(s)

p='out/handoff.json'; s=open(p).read()
a="The small closed square south-east of the large hall is open canal between the walkways"
assert s.count(a)==1
open(p,'w').write(s.replace(a,"The small square south-east of the large hall is canal between the walkways, joined to the canal east of the hall at its north-east corner"))

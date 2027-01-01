p='out/report.md'
s=open(p).read()
i=s.index('An alternate of 239/0.')
s="""# Review r1 of 296/0, Dynamis - Windurst [D], regeneration ticket

Review r1: the two names of ways into Dynamis are gone (F002, fixed). Looked at the 17 cells round them; nothing new.

## From review r0

"""+s[i:]
for a,b in [("Here they are wrong,","Here they were wrong,"),
(" The name Dynamis - Windurst [D] beside it misleads: raised."," The name Dynamis - Windurst [D] beside it misled: raised as F002, now gone."),
(" promises a way that is not there: raised."," promised a way that is not there: raised as F002, now gone."),
(" Dynamis - Windurst [D] is over water too, and is raised.",""),
("- The two Dynamis names carry the note","- The two Dynamis names, now taken out, carried the note")]:
  assert a in s,a
  s=s.replace(a,b)
open(p,'w').write(s)

p='out/report.md'; s=open(p).read()
a="An editor who knows the place can settle it.\n"
assert a in s
s=s.replace(a,a+"- In 3D a group of purple crystals stands at both points: two blades apart in E-9, three close together in I-6. The other two end chambers have none. So both teleports are real places, but the shapes do not tell which way each works. If people can also leave from I-6, the ticket is right and the name belongs there too.\n")
open(p,'w').write(s)

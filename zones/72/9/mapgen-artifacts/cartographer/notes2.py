p='out/report.md'; s=open(p,encoding='utf-8').read()
a="No point moved."
assert a in s
s=s.replace(a,"The two hall pieces run on 4 px over the ledge line, to (975, 1084) and (1073, 1084), because compose otherwise sets a dark stub on the top of each pale side. No line looks moved.")
open(p,'w',encoding='utf-8').write(s)
p='out/handoff.json'; s=open(p,encoding='utf-8').read()
a="(1077, 1084). The ledge,"
assert a in s
s=s.replace(a,"(1077, 1084). The hall's two walls overlap the ledge by 4 px there on purpose, so that compose sets no dark stub on the pale sides. The ledge,")
open(p,'w',encoding='utf-8').write(s)

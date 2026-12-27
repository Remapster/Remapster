p='out/report.md';t=open(p).read()
t=t.replace('CHECKS\n','''- `lint` and `doors`: nothing found. `reach`: all three exits reachable; the twenty islands are the tops of the rocks, on purpose.
- `drops`: 12 short drops beside walked floor have no line within 2 yalms, none longer than about 3 yalms. By their positions they lie at the cave walls, the exit tunnels and the bank of the east pool. The tallest, 2.5 yalms near (1176, 949), is at the foot of the rock spur, whose line runs close by.
''');open(p,'w').write(t)

p='out/report.md';s=open(p).read()
a="The other two, 1.2 yalm at (1130, 905) and (1046, 1033), are at bulges of the rock wall that the brief lists as no floor. I raised none."
assert a in s
s=s.replace(a,"The other two, at (1130, 905) and (1046, 1033), are short edges (2.8 yalm long, 1.2 high) where the rock's foot spreads out beside the wall. It is a low shelf (W-05), though a little wider than the 10 px that rule names, about 12 to 16 px. I raised none.")
open(p,'w').write(s)

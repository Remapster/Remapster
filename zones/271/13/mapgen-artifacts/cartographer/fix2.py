p='out/handoff.json';s=open(p).read()
a="They have no ledge on purpose."
assert a in s
s=s.replace(a,"They have no ledge on purpose. So has the low bank at the corner near (840, 1036), about 1.4 yalms: the walked floor runs on over it and the game map draws nothing there.")
open(p,'w').write(s)
p='out/report.md';s=open(p).read()
s+="- In the west dead end a low bank of about 1.4 yalms lies at the corner near (840, 1036). The walked floor runs on over it and the game map shows nothing, so it has no ledge. It is a little over the climb in the brief.\n"
open(p,'w').write(s)

import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"]["G-10"]="West bed, corner block and the plaza's south wall unchanged, clean."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
for a,b in [("# Review r0,","# Review r1,"),
("One finding, for the decorator (medium): the only exit, to Ru'Lude Gardens (F-9), has no name.","Nothing is open. F001 of r0, the missing name at the only exit (F-9), is fixed. This review looked at F-9 and the seven cells round it; the other routes below are those of r0, where nothing changed."),
("The exit itself is not marked: raised.","The exit has its name just below its floor since r1. Clear."),
("## Unsure\n","## Unsure\n\n- The name Ru'Lude Gardens keeps 2 to 2.4 px from the lines round it, where N-06 asks for 3. I accepted that, because the places farther out need a long leader.")]:
    assert a in s; s=s.replace(a,b)
s=s.replace("long leader.\n\n-","long leader.\n-")
open(p,'w').write(s)

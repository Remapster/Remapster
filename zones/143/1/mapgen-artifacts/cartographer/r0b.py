p='out/handoff.json'; s=open(p).read()
a='is a drop of 1.5 to 4 yalm beside the ramp from the west tunnel.'
assert s.count(a)==1
s=s.replace(a,'is a drop beside the ramp from the west tunnel: 1.5 to 3.5 yalm, and about 6 yalm on its short piece south of (918,871).')
open(p,'w').write(s)
p='out/report.md'; s=open(p).read()
i=s.index('## This round'); j=s.index('## Earlier\n')+len('## Earlier\n')
s=s[:i]+'''## This round
- hall-step-line: done. A natural ledge, ledge-7, follows the step in the big hall from ledge-6 at (918,871) to (985,872), over the points of the remark. The high side is north.
- Its east end is open, and so is the gap between ledge-6 and the north wall. The height map agrees with the remark: a sharp edge along the line, and a smooth slope from about x 987 on.
- heap-fifth-closed: was done in the last run and still holds.
- The handoff great-hall-ledge now describes both ledges; before, it said the step has no line. Nothing else in the drawing changed.

## Earlier
- heap-fifth-closed, in the last run: the tunnel at (972,1056) was closed on both sides of the heap. The game map leaves a gap there; the remark goes before it.
'''+s[j:]
a='- No line at a step of 1.5 yalm in the big hall, at (960,865), nor at a small shelf'
assert a in s
s=s.replace(a,'- No line at a small shelf')
a='at the west end of the big hall and'
assert a in s
s=s.replace(a,'at the west end and along the step of the big hall, and')
open(p,'w').write(s)

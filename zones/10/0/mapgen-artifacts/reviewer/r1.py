import json
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0, 10/0 The Shrouded Maw\n\nAll 31 cells looked at. Lint, reach, doors, drops, labels, leaders and decor-check are clear. One finding, medium, for the cartographer.",
"# Review r1, 10/0 The Shrouded Maw\n\nr0 looked at all 31 cells and raised one finding, F001: the north arm ended open. r1 looked at the five cells near the change. The arm is closed now, both corners join, and F001 is fixed. Nothing is open. Lint, reach, doors, drops and labels are clear.")
r("The end is open with no exit there: raised.","The end was open with no exit there (F001); walked again in r1, it is closed and reads as a dead end.")
r("By the data it is closed.","It is closed with a wall, as the data has no exit there.")
open(p,'w').write(s)

p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0 of 31/0","# Review r1 of 31/0")
r("Two findings: one medium for the cartographer (the bench in E-8), one low for the decorator (the boulder's fill).","No finding is open. F001 (the bench in E-8) and F002 (the boulder's fill) are fixed, and nothing new was found.")
r("Raised: the bench along the south wall in E-8 looks like a narrow way in from the east; the heights show a face of about 60 degrees there.","Walked again in r1: the bench along the south wall in E-8, raised in r0 as F001, is now closed and reads as raised rock beside the way.")
r("- lint: one gap, at (675, 1056). It is the finding on the bench.","- lint: nothing found; the gap at the bench is gone.")
open(p,'w').write(s)

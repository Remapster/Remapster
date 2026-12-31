s=open('out/report.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("# Report: 37/102 Temenos, r0\n\nThere were no findings and no remarks.\n","# Report: 37/102 Temenos, r1\n\nThere were no findings for this role and no remarks, in r0 or r1.\n\n## This round\nThe cartographer added two piers to each teleporter chamber and made the west shaft a hole. No decor touches these changes, so `decor.svg` and `labels.json` are as they were in r0. The new preview was looked at.\n")
r("They are drawn as pits, without an arrow.","The west one is now a hole and the east one a pit, so their fills differ on purpose. Neither has an arrow (E-09). The cartographer has asked the editor about the west one.")
open('out/report.md','w').write(s)

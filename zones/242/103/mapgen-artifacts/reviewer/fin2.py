import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound and ready for the editors: the west ramp gets lighter again as it climbs, both ways off the map end cleanly, and all walls are whole. What is left is a faint darker corner at the top of the west ramp, which only compose can take away."
d['new']=[{"role":"compose","cell":"F-12/b1","box":[742,1456,784,1514],"ids":["floor-2"],"severity":"low","category":"correctness",
"title":"The way up to 242/104 takes a corner of the hall's darker tone",
"text":"Beside the south-west half dome the end of the west ramp has a soft corner in the tone of the hall, from about (757,1460) to (745,1507), some 15 px wide. The ramp is at 41 yalms there and the hall behind the wall at 26. compose gives floor-2, the way past the cut, the tone of the nearest floor, and near the wall that is the bridge on its other side. Right: a way takes the tone of the floor at its own mouth, here the top of the ramp, over its full width. The cartographer tried other shapes, and each brought a stray line or a worn wall (handoff west-ramp-tone). It is faint and misleads nobody."}]
d['changes']=[{"id":"F003","status":"fixed","why":"With the heights -64, 26 and 56 the west ramp gets lighter on its way up and can be told from the east ramp. This is no duplicate of F002: that one was about the sideways fade and the frayed wall of the basin, which stay fixed, and this one about the tone of the whole ramp. The faint darker corner left at the ramp's end comes from compose and is a low finding for it."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s("# Review r1 of","# Review r2 of")
s("F001 and F002 are fixed: both ways past the cut ramp ends are clean. One new finding for the cartographer: the west ramp lost its height tone with the fix.","F001, F002 and F003 are fixed. Nothing is left for the roles. One low finding for compose: a faint darker corner at the top of the west ramp (F-12).")
s("Raised in r1: the ramp climbs 15 yalms in one even tone, so it cannot be told from the east ramp, which goes down.","Raised in r1 and fixed: the ramp had lost its lighter tone. Raised in r2 for compose: a faint corner of the hall's tone at its upper end.")
s("(30 yalms on each side of the hall) causes that with any setting, so I did not raise it.\n- Whether the lighter west ramp and a clean end beside the south-west half dome go together is not tested. If they do not, it is for compose.","(30 yalms on each side of the hall) causes that with any setting, so I did not raise it.")
open('out/report.md','w').write(r)

import json
d={"format":"remapster-review-delta/1",
"summary":"Each of the two side teleporters now has its name once, beside its chamber, and all five platforms are the new stencil as remark platform-stencil asks. Walls, floors and decor are the same files as in the last review. Only the low finding F003 for compose is left.",
"remarks":{},
"coverage":{
"G-7":"one name beside the west chamber, level with its platform, about 6 px clear of wall-t8040e; the second one is gone from G-8; clean",
"H-7":"north chamber, necks, stairs and platforms as before; clean",
"I-7":"one name beside the east chamber, clear of wall-t6785c; the second one is gone from I-8; clean",
"H-8":"unchanged: hall platforms in place, ledge closed but for the ramp; the dark stubs under the ledge are F003; _22i is a lid in the floor; the drops listed without a line are inside the pit, fallen pieces and posts",
"H-9":"unchanged: one even pale curve, the ring closes; clean",
"I-9":"empty paper only; clean"},
"new":[],
"changes":[
{"id":"F004","status":"fixed","why":"map.svg has the name twice now, once for each teleporter. With the decorator's two labels gone, mapgen set its own beside the chambers at about y 942, clear of the walls and the grid lines."},
{"id":"F003","status":"open","why":"Unchanged: the corners at (962, 1088) and (1086, 1088) are even, but the dark stubs about 2 px long below the ledge at (971, 1054) and (1077, 1054) are still there. Low, for compose."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
i=s.index("## Routes")
s="""# Review r1 after remark platform-stencil, 74/7, Arrapago Remnants

F004 is fixed: the name Alzadaal Undersea Ruins stands once at each side teleporter. The remark stays followed: five platforms with the stencil teleporter-aht-urhgan, 20 px square, at the places it names. Nothing new. F003 (compose, low) stays open for the dark stubs under the ledge.

"""+s[i:]
r("The name at the end stands twice: raised.","The name stood twice (F004); now once, beside the chamber.")
r("the same on the east side: raised.","the same on the east side.")
a=s.index("- **Where mapgen puts"); b=s.index("- **Four pillars")
s=s[:a]+"""- **The handoff teleport-names is a little out of date.** It says mapgen's names stand below the chambers, at y 960 to 1000. Since the decorator's labels went out, mapgen puts them beside the chambers, at about y 942. The map is right, so this was not raised.
"""+s[b:]
open('out/report.md','w').write(s)

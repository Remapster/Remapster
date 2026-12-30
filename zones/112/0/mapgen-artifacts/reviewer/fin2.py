import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is finished as far as this review can tell. The last fault, a drop without a line between two pits in E-7, is closed, and nothing else changed. All three exits can be reached, the pits and the pale far cliffs make the ways stand out, and the Outpost label stands as asked."
d['remarks']={};d['new']=[]
d['changes']=[{"id":"F011","status":"fixed","why":"wall-54 runs along the drop from wall-48 to wall-tbc40b and ends on both, and the drop is gone from the list. It is no duplicate of F010: that one asked for the crevasses to be filled as pits, this one for a line at a cliff between two of them, and both are done"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r(s[:s.index('## Routes')],"""# Review r2, map 112/0 (Xarcabard), 2026-12-30

F011 is fixed: wall-54 closes the drop between two pits in E-7. Nothing else changed on the map, no finding is open and none is new. The 8 cells round the change were looked at again; the other 31 were last looked at in r1.

""")
r("The gap at (663, 882) north of this route looks like a way and is a cliff: raised.","The gap at (663, 882) north of this route, a cliff that looked like a way, has its line since r2.")
a=s.index("- lint:");b=s.index("- stops:")
s=s[:a]+"""- lint: 35 loose ends, as in r1: far cliffs, ledges that run out into a slope, and the step at (1002, 911). I read the list in full in r0 only.
- drops: 54 beside walked floor with no line, the tallest 6.1 yalm. They are the barricades and beams on the snow, small stones and the tips of the crevasses.
"""+s[b:]
open(p,'w').write(s)

import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The far cliffs are pale now and the crevasses read as pits, so the field and its ways stand out clearly. The four findings of the last review are fixed. One opening is left that is none: between two pits in E-7 the snow breaks off 8 yalm, and the map shows a way there."
d['remarks']={}
d['new']=[{"role":"cartographer","cell":"E-7/c2","box":[655,874,671,890],"ids":["wall-48","wall-tbc40b"],"severity":"medium","category":"missing",
"title":"The gap between two pits at (663, 882) is a cliff, not a way",
"text":"Between the south tip of wall-48 at (664, 878) and the north tip of wall-tbc40b at (661, 886) about 7 px of floor stay open, so it looks like a way from the north-west snow to the east. It is none: the height map drops there from 19 to 11 yalm in one step at x 662, from y 880 to 883, mg view from (676, 884) shows a sheer face that joins the two cracks, and stops.geojson has an unseen wall along it that stops people from both sides. W-05 wants a line at such a drop. Before the pits were drawn the gap was about 5 px and I missed it. Right: one short natural wall line from wall-48's tip at (664, 878) by (662, 882) to wall-tbc40b's tip at (661, 886), ending on both. The gaps at the other tips stay open: the snow runs on there."}]
d['changes']=[
{"id":"F007","status":"fixed","why":"the line goes round the spur's tip at (681, 883) and ends on the pit wall-49, and the floor's edge goes with it"},
{"id":"F008","status":"fixed","why":"wall-33 is one pale line from (1367, 959) over the covered way to (1344, 983), as the game map draws it"},
{"id":"F009","status":"fixed","why":"all the far cliffs named are pale in map.svg, and the field's edge and the mesas keep their full strength where the pale lines meet them"},
{"id":"F010","status":"fixed","why":"the crevasses are closed pits filled up to their lines, and the way at (560, 944) is open; mg view shows the same kind of crack at wall-50, so that one is right too"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r(s[:s.index('## Routes')],"""# Review r1, map 112/0 (Xarcabard), 2026-12-30

F007 to F010 are fixed. One new medium finding for the cartographer: the gap between two pits at (663, 882), E-7, is a sheer drop with no line. All 39 cells were looked at again.

""")
r("The crevasses look like rocks: raised.","Walked again in r1: the crevasses read as pits, and the neck is open. The gap at (663, 882) north of this route looks like a way and is a cliff: raised.")
r("The far cliff over it is dark: raised.","The far cliff over it is pale since r1.")
r("Nothing new; F008 lies here.","F008 lay here and is fixed in r1.")
r("The dark far cliffs beside them read as walls: raised.","The far cliffs beside them are pale since r1 and no longer read as walls.")
i=s.index("- **The crevasses.**");j=s.index("- **The spur");k=s.index("- **Barricades")
s=s[:i]+"""- **The crevasses.** The game map leaves them out, and no editor has spoken about them here. W-12 is a new rule of 2026-12-29. Widened to 12 px they take much of the ground in E-7 and E-8, but the ways between them can still be seen.
"""+s[k:]
r("Three islands are parts of covered ways that a cliff on the land above crosses; the fourth,","Five islands are parts of covered ways that a cliff on the land above crosses, as the handoffs tunnel-end-1 to tunnel-end-4 say; the sixth,")
a=s.index("- lint:");b=s.index("- stops:")
s=s[:a]+"""- lint: 35 loose ends, one fewer than in r0. I read that list in full in r0 and not again; in the pictures all ends are far cliffs, ledges that run out into a slope, or the step at (1002, 911).
- drops: the tallest is new in the list, 7.8 yalm at (662, 882), and is raised. The others are the barricades and beams on the snow, small stones and the tips of the crevasses.
"""+s[b:]
open(p,'w').write(s)

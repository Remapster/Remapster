import json
p="out/review-delta.json";d=json.load(open(p))
d["changes"]=[{"id":"F002","status":"fixed","why":"Both labels are gone from the map with their dots and leaders, and Ru'Lude Gardens is the only name at the exit. This is no duplicate of F001: that one was about the missing name of the exit, which is still there; this one was about two names too many."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
p="out/report.md";s=open(p).read()
s="""# Review r1, 297/0 Dynamis - Jeuno [D], regeneration ticket

Nothing is open. F002 of r0, the two names of ways into Dynamis that came over from the original, is fixed: both are gone with their leaders. It is no duplicate of F001, which was about the exit's missing name. This review looked at the 31 cells round the change and walked the two routes there again; the other lines are kept.

"""+s[s.index("## Routes"):]
def r(a,b):
    global s
    assert a in s; s=s.replace(a,b)
r("The exit has its name just below its floor, but a second name, Dynamis - Jeuno [D], now points at the same spot. Raised.","The exit has its name, the only one there, just below its floor. F002 cleared up.")
r("The way is open, but the name Dynamis - Jeuno points into it as if an exit were there. Raised.","The way is open, and no name promises an exit in it any more. F002 cleared up.")
i=s.index('- The two names carry')
s=s[:i]+'- The two names taken out carried the note "feedback: dynamis-name", but this map has no feedback file. I take that remark to be about the original. An editor may decide otherwise. A later regeneration from the original may bring the names in again.\n'
open(p,"w").write(s)

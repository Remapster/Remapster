import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["K-9"]="unchanged: faint hook at (1398,1151) still there (F004), name and arrow clear"
d["summary"]="The west chamber is closed again on its old course, and nothing else changed. The map has all the ticket asks for. Left are the faint hooks at the exit ends, low and for compose, and the question to the editors where the way to Outer Ra'Kaznar really leaves the chamber."
d["changes"]=[
{"id":"F004","status":"open","why":"Unchanged: the faint hook at Yorcia Weald from (1398,1151) and the short one at Marjami Ravine (858,1306) are still there."},
{"id":"F009","status":"fixed","why":"The chamber is closed all round on its old course and the covered way is gone, so the exit has one place again. The handoff outer-rakaznar-gate puts the question to the editor and says what moves together."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r="""# Review r2, map 273/1 Woh Gates

All 15 cells of this review looked at. F009 is fixed: the west chamber is closed again on its old course. Nothing new was found. F004 (faint hooks at the exit ends) stays open, low, for compose. The ticket's points are all on the map: the glow of the red arrows, the longer tail of the two-way arrow, and the name of Outer Ra'Kaznar.

"""+r[r.index("## Routes"):]
def rep(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
rep("The chamber now has an opening in the south-west and the arrow starts elsewhere; raised.","The chamber is closed and the arrow starts behind its wall, see below.")
rep("then the opening stays and name and arrow move there. Or it is not known: then the chamber is closed, as the game map has it, and the arrow stays at the listed place in the rock.","then the wall opens there and name and arrow move with it (handoff outer-rakaznar-gate). Or it is not known: then all stays as it is now, the chamber closed as on the game map and the arrow at the listed place in the rock.")
rep("I asked for the second, as the remark says not to move the exit.","The map now has the second, as the remark says not to move the exit.")
open('out/report.md','w').write(r)

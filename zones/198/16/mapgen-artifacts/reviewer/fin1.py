import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All thirteen free-standing rock pillars of about 10 px and more have a closed outline with bare paper inside: the ten of ticket-2026-12-31 and the three of F006. The ways, pits, passages and the drop are as they were, and nothing is open."
d['remarks']={}; d['new']=[]
d['changes']=[{"id":"F006","status":"fixed","why":"wall-20, wall-21 and wall-22 stand round the three pillars in the boxes asked for: closed, bare paper inside, no mark, clear of the walls and of the other pillars. wall-10 to wall-19 are unchanged."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
q='out/report.md'; t=open(q).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("# Review r0 for the regeneration ticket","# Review r1 for the regeneration ticket")
r("All 30 cells were looked at.","r0 looked at all 30 cells, r1 at the 13 in and round the three changed ones.")
r("no mark of a hole. One new finding.","no mark of a hole. F006 is fixed, and there is no new finding.")
r("- New (cartographer, medium): three more rock pillars of the same size have no outline, at 1141,891 (I-7), 1202,1013 (I-8) and 1358,1038 (K-8).","- F006: fixed. The three further pillars, at 1141,891 (I-7), 1202,1013 (I-8) and 1358,1038 (K-8), have their outlines: wall-20, wall-21 and wall-22.")
r("clear. In I-7 one of two pillars is missing (raised).","clear, also round and between the two pillars in I-7.")
r("(J-9): clear. One pillar is missing in I-8 (raised).","(J-9): clear, with room round every pillar.")
r("clear. One pillar is missing in K-8 (raised).","clear, with room round every pillar.")
r("I looked at the tallest of the 61 without a line. They are the three missing pillars, bones, shells and narrow stalks.","54 beside walked floor have no line now. In r0 I looked at the tallest: but for the three pillars drawn since, they are bones, shells and narrow stalks.")
open(q,'w').write(t)

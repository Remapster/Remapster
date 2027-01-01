import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows one cave way from The Boyahda Tree to the arena, open all the way, with its walls at the foot of the rock. The bulge in F-3 is now shallow and round, as the ticket asks. Only the protocrystal marker outside the arena is left, for the editors to settle."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['changes']=[
{"id":"F001","status":"fixed","why":"The bulge is shallow and round with its tip at (775, 400), where the rock ends in the height map. wall-1 and the edge of floor-1 run through the same points, and the ground south of it is a gentle slope, rightly floor."},
{"id":"F002","status":"open","why":"The brief still has the marker at (1048, 1072), on the rock outside the rim; the rim is right by the heights. (1036, 1412) in H-11 stays the likely place, inferred from the square hole in the walkable floor. It needs a check in the game."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("The map is clean and can be read at once. Two findings: a notch in F-3 that is too deep (low, cartographer) and the protocrystal marker outside the arena (medium, data).",
"The map is clean and can be read at once. This run was for the notch in the north wall in F-3: it is now a shallow round bulge with its tip at (775, 400), on the foot of the rock, and wall and floor edge run alike (F001, fixed). Nothing new was found in the 41 cells. Still open: the protocrystal marker outside the arena (F002, medium, data).")
r("open all the way. Raised: the notch in F-3.","open all the way. Cleared up: the bulge in F-3 is right now.")
r("## Checked closely\n","## Checked closely\n\nThe slopes of the south shelf and of the hollow in J-8 were measured in the review before this one, and not again: wall and heights there look the same.\n")
r("`reach`, `lint`, `doors`, `labels`, `leaders` and `decor-check` found nothing.","`reach`, `lint`, `doors`, `labels`, `leaders` and `decor-check`, run again in this review, found nothing.")
open(p,'w').write(s)

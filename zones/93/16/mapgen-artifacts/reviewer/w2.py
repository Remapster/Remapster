import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave follows the data, with all four passages and the three door openings open. Each upper terrace now has one ledge from wall to wall, and the sides of the four passages are solid and fade out, both as the zone review asked. Nothing is left to change."
d['coverage'].update({
"H-8":"ledge-1 closes the north terrace from wall to wall and follows the drop to within about 2 px; ledge-3 is gone and the lower step has no line, as F003 asks. The place reach calls an island is this terrace: the edge is steep all along, so the reason in terrace-north holds. The drops listed are the lower step, hoist parts, boulders and rock feet",
"I-8":"ledge-2 closes the east terrace from wall to wall along the drop; ledge-4 is gone. The island reach names is this terrace, and the reason in terrace-east holds. The north-east passage has solid, fading sides",
"H-9":"the south passage floor-4 has solid sides that fade out; the south wall is unchanged",
"I-9":"the arena's south-east corner follows the data; clean"})
d['changes']=[
{"id":"F002","status":"fixed","why":"ledge-4 is no longer drawn (F003 took it out), so its blunt end is gone from this map"},
{"id":"F003","status":"fixed","why":"ledge-1 and ledge-2 now meet the wall at both ends and lie on the drop, also at their new ends, where the ground still falls 1.3 yalms or more at about 50 degrees or steeper; ledge-3 and ledge-4 are gone"},
{"id":"F004","status":"fixed","why":"the sides of floor-2, floor-3, floor-4 and floor-5 are solid, go on from the walls without a gap and fade out at the open end"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 93/16 after the zone review, Ruhotz Silvermines

F002, F003 and F004 are fixed, and there is no new finding.

What I am unsure of:

- Whether players can climb onto the two upper terraces. The map now shows them closed off by `ledge-1` and `ledge-2`. The edges fall at about 50 degrees or more all along, but the walkable floor runs over them without a break. Only a look in the game settles it.
- The fronts of the lower step, near (1050,1002) and (1110,1050), drop about 2.2 yalms and have no line. By W-05 alone they would have one (F001); F003 takes them out so that the zone's halls look alike. An editor may want to decide this for all of them.
- I see only this map, so I could not compare it with 93/14 and 93/18, nor check whether they have a red one-way arrow at such terraces. The decorator drew none here, and I agree: as drawn, nobody gets up there.
- The two hoist decks and the rubble heap are left out because the game map does not draw them (T-06). They are large, and an editor may want them as landmarks.
""")

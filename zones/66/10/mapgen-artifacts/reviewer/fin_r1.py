import json
d=json.load(open('out/review-delta.json'))
d['summary']="Both faults of the ticket are put right: each of the 37 log bridges is closed towards its hall by a solid ledge, with no stubs left, and the red arrow in the east cave is smaller and lies clear of ledge and walls. The two east halls now show by one small arrow each that their banks lead down only. No new finding."
d['new']=[]
d['changes']=[
{"id":"F005","status":"fixed","why":"At all 37 log bridges the two ledges now share an end point and run along the bridge's inner edge, and the 56 stubs are gone; the ledge walk is open along the wall. No way people walk was shut by it. It is no duplicate of F001, which was about the bridges being missing and stays fixed: they are all there."},
{"id":"F006","status":"fixed","why":"The arrow has K 0.45 and crosses ledge-t46d28 nearly squarely. Measured on the finished map, its head lies wholly on the low side, its tail on the high side, with more than 2 px free to the walls, and the ledge shows on both sides of it."},
{"id":"F007","status":"fixed","why":"one-way-ne-hall and one-way-se-hall each start on the ledge walk, cross its ledge and point down to the low floor, clear of the wall and the trees. It is no duplicate of F004, which was about the trees and stays fixed."}]
json.dump(d,open('out/review-delta.json','w'),indent=1)
t=open('out/report.md').read()
i=t.index('## Routes')
t="""# Review r1 for the regeneration ticket, map 66/10

F005, F006 and F007 are fixed. No new finding. All 17 cells were looked at again.

- **Bridges (ticket fault 1):** done at all 37. A solid ledge closes each one towards its hall, and the 56 stubs are gone.
- **Arrow in J-9 (ticket fault 2):** done. It is smaller (0.45), and its head lies wholly on the low side, clear of ledge and walls.
- **East halls:** each has one small red arrow from the ledge walk down to the low floor.
- F005 and F007 are no duplicates of F001 and F004: those were about bridges and trees that were missing, and they are still there.

"""+t[i:]
for a,b in ((" The bridges look like breaks in the ledge walk: raised."," The ledge walk now reads as one way over the bridges."),
 ("From there nothing leads up to the ledge walk: raised.","From there nothing leads up to the ledge walk, and the new arrow says so."),
 (" The arrow's size: raised."," The smaller arrow reads well."),
 ("to the southeast hall: clear.\n- Southwest","to the southeast hall: clear; its new arrow shows the drop.\n- Southwest"),
 ("- **Arrows in the east halls.** If","- **Arrows in the east halls.** They follow E-09. If")):
    assert a in t,a
    t=t.replace(a,b)
open('out/report.md','w').write(t)

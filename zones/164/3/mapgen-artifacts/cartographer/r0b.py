p='out/drawing.svg';s=open(p).read()
old='M940,990 L943,993 L950,993 L954,991 L953,989 L948,987 L943,988 Z'
new='M940,989 L941,992 L946,993 L953,993 L954,990 L951,988 L944,987 Z'
assert s.count(old)==2
open(p,'w').write(s.replace(old,new))
p='out/report.md';r=open(p).read()
head='# Garlaige Citadel [S], map 164/3\n'
assert r.startswith(head)
r=r[len(head):].replace('## This run (regeneration ticket), round r0','# The run before, round r0 (regeneration ticket for north-way-covered)',1)
r=r.replace('left out: one in the cave, four in the upper hall.','left out: four in the upper hall. (The rock in the cave, left out then, is drawn now: F009.)')
new_=head+'''
## This run (regeneration ticket), round r0
- ticket-2026-12-31, F009: done. The free rock in the cave (G-8) has one closed natural outline, wall-25, x 940 to 954 and y 987 to 993, along the gap in the height map. Its floor is taken out of floor-4, so bare paper shows inside. In the preview the way is open on both sides. The game map leaves the rock out; W-08 asks for it all the same.
- north-way-covered: was done in the run before and still holds; floor-3 is unchanged.
- The handoff entry left-out no longer names this rock; the new entry free-rock does.
- Nothing else changed.

What `svgq.py finish` still lists, all of it there before this run: the free end of the rock spur wall-5, and drops with no line in the upper hall and on the two low stages in the cave. I did not look at each of these again.

Unsure:
- The foot of the rock slopes out a little, mostly to the south. The outline follows the rock itself and not this foot, so people may be stopped a little before the line.

'''
open(p,'w').write(new_+r.lstrip('\n'))

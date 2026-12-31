import json
p='out/decor.svg'; s=open(p).read()
for a,b in [('L1075,1028','L1077,1028'),('L1075,1036','L1076,1036'),('L1075,1012','L1076,1012'),('L1075,1020','L1077,1020'),
 ('<g id="foot-passage" data-name="Foot Passage">\n</g>\n','')]:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='foot-passage-unnamed']
for e in h:
    if e['id']=='spiral-is-stairs':
        e['text']="The spiral has real steps, as the reviewer confirmed (F003): level treads of about 6 degrees with risers of 0.2 to 0.3 yalm, some 60 a turn. 40 lines are drawn, about 5.5 px apart in the middle of the stairs. Since close-the-ring they run from wall to wall all round, the east side too. Whether the ramp of 158/6 has steps too is not checked."
h.append({"id":"no-stair-dashes","for":["reviewer"],"applies_to":{"box":[968,968,1080,1080]},"text":"E-03 asks for dashes along the rims where spiral stairs go on to the next map. None are drawn: the ring stands for all turns at once, the step lines go all the way round, and both rims are closed walls by close-the-ring, so there is no last step and no free rim for a dash."})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 158/5, round r0 (regeneration ticket)

No findings and no feedback for the decorator. The floorplan changed by the remark close-the-ring: the passage in the east is gone and the outer wall is closed.

## Changed
- **Stairs** (`stairs-spiral`): the four step lines in the east stopped 1 to 2 px short, fitted to the old gap. They now run to the closed wall like the other 36.
- The empty group `foot-passage` is out of `decor.svg`, and its entry out of the handoff.

## Kept
- **Stairs** on the whole spiral: 40 fanned lines. The steps are real (F003, withdrawn by the reviewer).
- **Tower outline** (`tower-outline`): the large scalloped line of the game map, faint. Only the game map has it.

## Left out
- Water: there is none.
- Labels: the game map prints only its title, and the data gives no exit label.
- The label "Elevator": the floor with the possible lift is not drawn, and no file names a lift.
- Dashes for stairs that go on (E-03): the ring shows all turns at once between two closed walls, so there is no last step to start from.

## Unsure of
- Whether the editors want the scalloped outline, as nobody can reach anything there. It is one element and easy to take out.
- Whether the ramp of 158/6 has steps as well. If it has, that map may lack its step lines. Not checked in this round.
''')

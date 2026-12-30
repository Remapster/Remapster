import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='crystals-half-opacity':
        e['applies_to']['box']=[456,836,802,884]
        e['text']="The two walls of crystal north of the plateau (crystal-north-west, crystal-north-east) have half-opacity lines on purpose: they stand on high ground nobody reaches, like the cliff lines they join. The two in the halls are at full strength, as they close walkable floor."
    if e['id']=='crystals-cover-wall-ends':
        e['applies_to']['box']=[456,836,802,884]
        e['text']="The outlines of the two north crystals run through the ends of wall-5 to wall-9, so that the cliff lines stop at the crystal with no gap. decor-check names crystal-north-west on wall-6: this is intended, the paper fill covers the last few px of that line at both its ends."
h.insert(0,{"id":"crystal-pointed-ends","for":["reviewer"],"applies_to":{"box":[456,836,1398,1160]},
"text":"All four walls of crystal end in points on purpose, by the remarks west-hall-crystal-ends, east-hall-crystal-ends and north-crystal-ends. The texture map shows square ends; the remarks and L-01 go before it here. The middle parts follow the texture map as before. The points of crystal-north-east are short and rather blunt, because its sides must pass through the wall ends only a few px from the points the remark gives."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Report of the decorator, 127/0, round r0

A run for changed feedback: three remarks, no findings. Only the ends of the four walls of crystal changed.

- **west-hall-crystal-ends**: done. The two straight lines are gone; the sides of crystal-west-hall meet in uneven points at 954,968 and 1150,1108. The long sides beside the hall are as they were. The wall ends at 970,998 and 1121,1106 meet the crystal's edge.
- **east-hall-crystal-ends**: done. The two upright lines are gone; the sides of crystal-east-hall meet at 1222,1133 and 1396,1135. The sides between x 1254 and 1369 are as they were. The wall ends at 1254,1144 and 1369,1145 are covered.
- **north-crystal-ends**: done. crystal-north-west narrows to 458,870 and 549,850, crystal-north-east to 675,846 and 800,846. The outlines run through the ends of wall-5 to wall-9, so no gap is left. Middle parts, paper colour and half opacity are kept.

Not changed: the four rock fills in the halls and the exit label "Qufim Island" with its arrow. The label check is clean. decor-check names three rock fills and crystal-north-west on wall-6, all intended (see the handoff).

Unsure of:
- The points of crystal-north-east are short and rather blunt: the cliff lines end only 4 to 8 px from the points the remark gives. Slimmer points would need those cliff lines to end nearer the middle of the crystal, or points farther out.
- The south-east point of crystal-west-hall has a nearly level lower side, as it runs from the wall end at 1121,1106 to 1150,1108.
- Whether the rock fill in the boulders is wanted, as the game map has no boulders.
''')

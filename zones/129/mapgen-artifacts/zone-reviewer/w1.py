import json
W={'F001':'All four chasms are closed outlines filled brown, and the arena wall joins each on both sides. They run as far back as those on maps 9 and 17, so they match.',
'F002':'The hole at (1115,1012) is filled brown up to its line, as on maps 3, 5 and 13.',
'F003':'The loose lines are gone; the four pits are closed and filled. They are shorter than on maps 9 and 17, but like those on maps 1, 13 and 14.',
'F004':'The spiral has a wall line that winds in to the middle and is open at the south; it looks like the one on map 3.',
'F005':'The thin decoration line is gone; only the ledge shows the spiral.',
'F006':'The line now winds in to the middle and reads as the same spiral as on maps 3 and 15.',
'F007':'The shell is gone and the terrace is plain floor, as on maps 1, 3, 8 and 17.',
'F008':'The arrow is gone. The terrace shows its ledge and two ramps, as on maps 7, 10 and 15.',
'F009':'The outline is gone and the floor runs on without a patch.',
'F010':'All three outlines are gone and the floor is plain there.',
'F011':'Both outlines are gone and the floor runs on under them.'}
s='All 11 findings are fixed, and nothing new came up. Pits, spirals, terraces and small rocks are now drawn alike on all 18 maps, and all 46 passages are still in line and open on both sides.'
json.dump({"format":"remapster-review-delta/1","summary":s,"new":[],"changes":[{"id":k,"status":"fixed","why":v} for k,v in W.items()]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('# Zone review r1 of zone 129\n\n'+s+'''

## What I am unsure of

- **Chasms.** The game map draws them as pairs of open lines. All 13 maps that have them now fill them brown as pits (W-12). It is for the editors to say if they want the lines of the game map instead.
- **How much of a chasm is drawn.** Behind the cave wall some are cut short (maps 1, 4, 13 and 14) and some are nearly whole (maps 9, 17 and 18). It misleads nobody, so I raised no finding.
- **Rim of the chasms.** Most maps draw a small ledge round the worn edge in front of the larger chasms. Map 18 lets the fill reach to that edge instead. I left it at that.
- **Shells and small rocks.** They are now left out on every map. Drawing them everywhere would be as consistent.
- **Terraces.** None has a red arrow now, as each has ramps. A strict reading of E-09 could ask for one at every ledge.
''')

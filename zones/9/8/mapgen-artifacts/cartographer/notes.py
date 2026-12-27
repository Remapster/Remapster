import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='exit-spelling']
by={e['id']:e for e in h}
by['loops-from-game-map']['text']="The three corridor loops are drawn as ordinary floor from the game's map; this map's own data has no geometry there. The surveyor measured the same loops in another copy of the tower (loops-measured): the drawn walls agree with it within about 1 px."
by['narrow-doorways']['text']="By remark narrow-doorways, seven doorways are drawn at their measured width of 10 px, though the game's map shows them at full width: (992,890), (890,1056), (1158,992), (1030,1184), and the ways to the loops at (1082,864), (864,966), (1184,1082). They are open, not gaps to close. The far leg of each loop, at (1082,928), (928,966), (1120,1082), stays at full width because the remark says to leave the loops as they are. The surveyor has now measured narrow doorways there too, in another copy of the tower, and R-06 would want them narrow: a question for the editors, not a mistake. Pillars along the halls are left out."
by['stair-end']['text']="The staircase walls stop at the zone line (y 1360) and a short way fades out to the south, as on the game's map. The way is marked data-covered=\"no\": compose dashed its sides because of the ceiling, but the whole tower has one, nothing else lies over the way, and the game's map draws it open. The data's landing round the corner to (960,1408) lies past the zone line and is left out."
h.append({"id":"stairs-south","for":["decorator","reviewer"],"text":"Real stairs here, left as plain floor for the decorator (F-08). Steps run east to west across the whole width, x 883-909. First flight y 1228-1328, landing y 1328-1344, second flight from y 1344 on past the zone line at y 1360. The climb is north to south, 0 to about 10 yalms at the zone line.","applies_to":{"box":[883,1228,909,1388]}})
h.append({"id":"no-holes","for":["decorator","reviewer"],"text":"This map has no holes and no pits: the floor is closed everywhere in the data. The closed blocks inside the loops are solid, so they carry no mark.","applies_to":{"box":[838,838,1210,1210]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Map 9/8

## This run: to the style guide of today

- **Walls**: all laid stone, so all stay straight `rm-s-wall_built` (W-01, W-02). The hub's four wall pieces are now drawn as smooth curves; before, the finished map showed them with visible corners. They stay within about 0.4 px of the old circle.
- **Exit to Beaucedine Glacier**: the sides of the way past the zone line are solid and fade out, no longer dashed (E-02). compose took the tower's own ceiling for something lying over the way; the game's map draws the way open.
- **Floors**: laid floor throughout, already right. No change.
- **Holes and pits**: the data has none here, so nothing is marked.
- **Labels and stairs** are the decorator's. Where the stairs are is in the handoff.
- Nothing else is moved.

## Remarks

- `narrow-doorways`: still followed. The seven measured doorways are 10 px wide; the loops are as they were.

No findings to answer.

## For the editors

- The surveyor has now measured the loops in another copy of the tower. The far leg of each loop also has a doorway about 10 px wide there: at (1082,928), (928,966) and (1120,1082). The style guide (R-06) wants a doorway at its true width; `narrow-doorways` says to leave the loops as they are, because they had no measured geometry. I followed the remark. Should these three be narrow too?

## Left out or moved on purpose

- The walls that close three rooms in this map's data (y 890, x 890, x 1158): the game's map and the other copy of the tower have the long rooms.
- Hall pillars, steps of 0.25 yalm, and the staircase past the zone line.
- Traced pieces `wall-te9d4e` and `wall-t82102` are part of the long staircase walls; `wall-t3570a` (corner past the exit) and `wall-tcb648` (a pillar) are not drawn.

## Unsure

- The three far doorways, as above.
- The 3 px wall line takes about 3 px off each doorway's clear opening on the finished map.
''')

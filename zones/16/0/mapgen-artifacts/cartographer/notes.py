import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
s=d['spire']
s['text']=("By remark spire-ground-plain-floor the way to the Spire of Holla and the ground round it are plain floor of the South-East Island, in floor-17, "
 "with one closed natural wall round them, wall-ta0d58. Nothing fades and nothing is pale there, and floor-90 is gone. The data has no walkable floor there and the way leads to another zone: the difference is meant. "
 "The two short gate walls at y 1088, wall-20 and wall-21, stay, with 12 px open between them. The way is narrow at y 1042 to 1056, about 9 px, but open. "
 "The tower itself is not drawn here: from above it stands round 1440,930, on this floor. In the preview the exit arrow at 1440,900 to 1440,995 and the name across the outline at y 875 are still those of the last run, and no longer fit this ground.")
g=d['gates']
g['text']=g['text'].replace('as wide as the door.','as wide as the door. Behind z0g0 lies the floor round the Spire of Holla.').replace('Behind each of the three is','Behind each of the three gates is')
r=d['ruins-south-east']
r['text']+=(" wall-22 runs unbroken from 1219,1200 to 1270,1200 by remark close-shut-ruin-door: a wooden double door stands shut there, and it is no door in the data. The floor data runs on under it. People walk round the ends of the wall.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Report, map 16/0, round r0 of the regeneration for remarks spire-ground-plain-floor and close-shut-ruin-door

**Remark spire-ground-plain-floor: done**
- floor-90, the way that faded out, is gone. floor-17 runs on through the points of the remark, without a seam.
- wall-ta0d58 takes the same points as natural wall and is now one closed outline round the island, the way and the Spire's ground.
- wall-20 and wall-21 stay, with the 12 px open between them.

**Remark close-shut-ruin-door: done**
- wall-22 is now one straight built wall from 1219,1200 to 1270,1200. wall-23 is part of it and gone as a line of its own. The other ruined walls are as they were.

**Remarks openings-are-pits and yard-fences-missing: were done, nothing changed**
- The seven openings still have data-pit="1", and the fence pieces wall-91 to wall-106 are all there.

**Looked at**
- The whole map in the preview, and both changed places up close. The way to the Spire is open, about 9 px wide at its narrowest.
- The two short drops without a line that finish names, near 830,1129 and 846,1064, are a plant and a gravestone in the yard. They need no line.

**Unsure**
- The preview still has the exit arrow and the name of the last run on the Spire's ground. They are the decorator's to change.
- Whether wall-64 to wall-84, drawn before remark yard-fences-missing, were each tried in the game. The way to the north-west of the island depends on wall-64 and wall-65.
- Whether people fit through the narrow ways in the yard, about 5 to 7 px from line to line.
- The game map shows neither fences nor ruins, and could not be lined up exactly with the data. Positions follow the data.
""")

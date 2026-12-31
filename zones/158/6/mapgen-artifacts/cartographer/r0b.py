import json
p='out/drawing.svg'; s=open(p).read(); assert s.count('data-hole="1"')==1
open(p,'w').write(s.replace('data-hole="1"','data-pit="1"'))
h=json.load(open('out/handoff.json')); H={e['id']:e for e in h}
for k in ('hall-shown','open-corridor-ends','shaft-hole'): del H[k]
H['pillars-left-out']={"id":"corridor-straight","for":["reviewer"],"applies_to":{"box":[1073,1000,1216,1050]},"text":"The shallow scallops of the corridor and its widening by up to 6 px near x 1110 to 1130 are left out on purpose: the walls run straight past them."}
H['door-4e1']['text']="The doorway of _4e1 is drawn as two short jambs at x 1216, with 18 px open between them, about the width of the door. The corridor is 28 px wide on both sides of it. The game map draws a line across it there; the way is open, so none is drawn. lint calls the two jambs stubs; they are meant."
H['even-tone']['applies_to']={"box":[970,970,1260,1080]}
H['one-outline']={"id":"one-outline","for":["reviewer"],"applies_to":{"box":[970,970,1218,1080]},"text":"wall-1 is one line from the door along the corridor, round the ring and back to the door. Cut into several lines, compose breaks its curve into short straight pieces."}
new=[
{"id":"hall-left-out","for":["decorator","reviewer"],"applies_to":{"box":[1200,820,1612,1178]},"text":"For the remark hall-behind-exit the hall and its five corridors are taken out, floor and walls. The data still has walkable floor and traced lines there, and measure.py drops lists drops there: all of it belongs to the map of Lower Delkfutt's Tower. The game map draws a fork past x 1258 without floor colour; it is left out too. Anything drawn or lettered for the hall has no floor under it now."},
{"id":"exit-lower-delkfutt","for":["decorator","reviewer"],"applies_to":{"box":[1210,1004,1262,1044]},"text":"The door _4e1 at (1216, 1024) is the exit to Lower Delkfutt's Tower, by the remark hall-behind-exit. The brief's table of exits and exits.json do not have it, so no label is there by itself: it needs one. floor-3 is the short way on, in context, from x 1216 to 1258; compose dashes its sides, as it lies behind a door, and fades it out."},
{"id":"shaft-pit","for":["reviewer"],"applies_to":{"box":[1004,1004,1044,1044]},"text":"The shaft is now marked data-pit, no longer data-hole, by W-12 as of 2026-12-30: a shaft over lower floor is a pit where a rim keeps people out, with 158/2 of this same tower as the example. mg view from (1052, 1024), height 30, yaw 270, shows the curb as a parapet. Measured every 15 degrees on turns 1 to 8 it mostly stands 0.9 to 1.6 yalm over the step beside it, at a few spots 0.7 to 0.8, so by height alone it is close to the 1 yalm people can climb. Nobody has tried it in the game as far as the data here says."}]
json.dump(new+list(H.values()),open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Upper Delkfutt's Tower, map 158/6, r0 of the regeneration run

## Remarks

- hall-behind-exit, done: the hall and its five corridors are gone, floor and walls (wall-2 to wall-5 with them). The door at x 1216 keeps its two jambs and is open in the middle. The corridor's walls end at (1216, 1010) and (1216, 1038). Behind the door lies only floor-3, in context, from x 1216 to 1258 and y 1010 to 1038, with no walls of its own. In the preview compose dashes its sides and fades it out.

There were no open findings.

## Changed without a remark

- The shaft is marked as a pit, no longer as a hole. W-12 has a new part of 2026-12-30: a shaft that a rim keeps people out of is a pit, with map 158/2 of this tower as its example. A curb runs round this shaft too. The outline is unchanged; only the fill is browner.

## Unchanged

- The ring, the shaft's outline and the corridor west of the door. All eight turns are one ring, as on the game map.

## Moved or left out on purpose

- The ring's circle lies up to 4 px off the foot of the wall, which is not quite round.
- Left out: the short lines inside the ring, the seam in the north, the scallops of the corridor and its slight widening near the tower.
- The fork that the game map draws past the door, as the remark asks for the straight corridor only.
- The tone is even, so the map does not show by tone that the tower climbs.

## Unsure

- Pit or hole: the curb mostly stands 0.9 to 1.6 yalm over the step beside it, at a few spots 0.7 to 0.8, and people climb up to 1 yalm. If players can hop over it and drop to the foot, it is a hole. The last report gave 1.2 to 1.4 yalm, from fewer places.
- The data names no exit at the door. That it leads to Lower Delkfutt's Tower rests on the remark, and the label has to be added by the decorator.
- Whether the editors want the tower's climb shown in some way, such as a label.
""")

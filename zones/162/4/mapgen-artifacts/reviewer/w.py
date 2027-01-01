import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map matches the data and the game map: halls, corridors, terraces, both doors and the passage are in place, and every way people walk is open. The two terrace edges have no red arrow: the data does not show that people get up there, so the ticket's condition is not met and the question goes to an editor. Only the low finding F001, for compose, stays open."
d['remarks']={"decorator:ticket-2026-12-31":"followed: checked against the data, and left without arrows as the remark asks where it does not hold. True: both edges drop 3.7 to 3.9 yalm, no railing shows in 3D, and no way back up is known. Not shown: that people get up there. All six drops in stops.geojson have their top as not reached, both terraces are out of reach in the brief, and the events e4i6 and e4i7 name no target or arrival. The hand-set arrival from 162/3 is in the east chamber at (1127, 929). An editor who knows the game must say whether people are brought up; if so, each edge needs one small arrow."}
d['coverage']["H-8"]="corridor openings and the corner of the south hall join; ledge-2 meets wall-2; the sealed end is pale"
d['coverage']["I-8"]="east part of the south hall: corners join, the corridor from the east chamber is open, the sealed end is pale"
d['coverage']["H-9"]="only the last px of the sealed end's pale lines, cut off square (F001)"
d['coverage']["G-7"]+="; no arrow on the terrace edge, see the remark; the 1.2 yalm drops are the round platform (W-05)"
d['coverage']["G-8"]+="; no arrow on the terrace edge, see the remark; the 1.2 yalm drops are the round platform (W-05)"
d['coverage']["I-7"]+="; the 1.1 yalm drops at x 1101 are low raises along the west wall, no line needed (W-05)"
d['changes']=[{"id":"F001","status":"open","why":"looked at again at zoom 8 at I-6, and at G-7 and G-8: the pale lines still end square, about 1.5 px past their floor. It is for compose and low."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 162/4 (Castle Zvahl Keep), regeneration ticket of 2026-12-31

All 9 drawn cells were looked at. No new finding. F001 (low, for compose) stays open: the pale lines of the sealed corridor ends are cut off square (W-10).

## The ticket: red arrows on the two terrace edges

The map has none, and I agree with the decorator.

- **True:** both edges drop 3.7 to 3.9 yalm. No railing shows in 3D, and no way back up is known. Size is no obstacle (L-06).
- **Not shown:** that people get up there. `stops.geojson` has the top of all six drops as not reached. The event points e4i6 and e4i7 name no target or arrival. The arrival from 162/3, set by hand, is in the east chamber at (1127, 929).
- **Against a firm no:** the hidden chamber, which people can reach, has an event point of the same size on the same kind of round platform (e4i5). The three may belong together, but nothing in the data says so.

**Question for an editor:** are people brought up onto the terraces? If so, each edge needs one small arrow pointing east (E-09); the decorator's handoff terrace-drops-no-arrow has the positions. If nobody gets there, whether the lines should be paler (F-03) is also an editor's choice, as the game map gives the terraces its floor colour.

## Routes

- Passage to map 3 to the Throne Room, north way: I-7, I-6, H-6, H-7, G-7. Open all the way; the exit has its name and arrow.
- The same by the south way: I-7, I-8, H-8, H-7, G-7. Open all the way.
- West hall to the hidden chamber: H-7. Open at the door; a dead end with a round platform.
- West hall to the terraces: G-7, G-8, H-7, H-8. Full lines, so they read as closed, which fits the data. Why they are there the map does not say; see the question above.
- Six sealed corridor ends: pale, with the hall wall unbroken. They read as out of reach.

## Unsure

- **Terraces.** See the question above.
- **Hidden door.** The game map shows neither the door at (1005, 928) nor the chamber behind it. It is drawn open by R-07, so the map gives the secret away. An editor may want to say whether that is meant.
- **Sealed corridor ends.** This time I saw them only from above. That their walls are closed in 3D is from the cartographer's handoff and the last review, which looked at one.
""")

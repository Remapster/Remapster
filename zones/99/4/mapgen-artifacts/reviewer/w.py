import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its original, and the two fire stands in place of the statue in the trap room are right for this zone. The way past the north drop is broken again: its side walls end square at y 576 instead of fading out. The arena still has no drop shadows, because this map's data lacks it. The name Trap Floor is gone from the original but still stands here.",
"remarks":{},
"coverage":{
"S1":"The 3D view shows two fire stands and no statue in the trap room, so bowl-trap-1 and bowl-trap-2 are right. The name Trap Floor should go (new finding). The arena stands in the zone view, so it is right to keep it although this map's data has no ground there; its drops have no shadow (F001).",
"S2":"The side walls past the drop end square at y 576, and the floor beyond has no sides (F004, open again). The arrow still pales the drop line and the walls (F005). One arrow only, pointing north.",
"S3":"The two west rooms and their corridors are as in the original and the game map. The new lamps hang from the ceiling and change no floor or wall, so nothing is drawn for them.",
"S4":"The two east rooms, the halls and the fire stands are as in the original. The new lamps hang from the ceiling, so nothing is drawn for them.",
"S5":"The passage to 99/3 is open, with solid sides that fade out, as in the original.",
"whole":"Beside the original only the way past the north drop, the trap room and its name differ. The game map and texture show no other way, wall, road, water or building. The map has no exits to other zones, so there are no exit names or arrows to check."},
"new":[{"role":"decorator","cell":"H-7/c2","box":[1010,850,1122,878],"ids":["trap-floor"],"severity":"low","category":"design",
"title":"The name Trap Floor is still here, though the original has lost it",
"text":"original.svg has no name at the trap room any more, and this map still has the label trap-floor. The trap door _2r8 is no difference listed for this zone, so there is no reason for the two maps to differ. R-07 has a trap floor as plain floor, with a label only where the game map or a remark names it; the game map prints no name here and there is no remark. Right: take the label trap-floor out of labels.json. The fire stands bowl-trap-1 and bowl-trap-2 stay."}],
"changes":[
{"id":"F001","status":"open","why":"Still so: the group for drop shadows (shading.gen.drops) is empty in map.svg and filled in original.svg. The arena's ground now has the darker edge of natural ground, so it looks less flat, but the drops at the terrace and bridges have no shadow of their own. It waits for the editors' decision on the cut."},
{"id":"F004","status":"open","why":"It is back in another form. wall-9, wall-10 and floor-1 now run north to y 576, as in the original, but floor-2 still covers y 556 to y 588. So compose adds no sides past y 576: both walls stop square at about y 574, and the floor beyond has no walls. In the original floor-2 covers y 544 to y 576, joins the end of floor-1, and the walls go on and fade out. Right: give floor-2 the original's shape, (986, 544) to (998, 576), with data-covered=\"no\", and leave wall-9, wall-10, floor-1 and ledge-4 as they are."},
{"id":"F005","status":"open","why":"Still so: the drop line ledge-4 at y 588 is grey-brown, and so are parts of both walls beside the arrow. The original shows the same, so it is for compose on both maps."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 (loop 3) of 99/4, Castle Oztroja [S]

Open:
- F004 (`cartographer`, medium), open again: the walls past the north drop end square at y 576 instead of fading out. The walls now have the original's length, but `floor-2` kept its old place.
- F001 (`data`, medium): this map's data lacks the arena, so its drops have no shadow. It needs the editors' decision on the cut.
- F005 (`compose`, low): the light border of the one-way arrow pales the drop line and walls. The original has the same fault.
- New (`decorator`, low): the name Trap Floor is gone from the original and should go here too (R-07).

The statue of the original is rightly left out: the 3D view shows two fire stands in the trap room and no statue.

What I am unsure of:
- **How far the north way should go.** I asked for the original's shape, which ends at y 544. The cartographer's handoff says map 99/2's corridor turns east at y 556, so the faded end may run about 12 px past the turn. I did not check this against 99/2.
- **Trap Floor.** I take its absence from the original as meant, because it fits R-07. I did not see who removed it or why.
- **The cut.** That the arena is in none of the zone's other maps is the surveyor's finding. I saw only that it stands in the view of the whole zone.
- **The way into the arena.** That people fall in through the trap door _2r8 comes from the geometry and was not tested in the game.
""")

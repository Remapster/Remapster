import json
p="out/handoff.json"; h=json.load(open(p))
h=[e for e in h if e["id"]!="hall-wall-fade"]
for e in h:
    if e["id"]=="corridor-end":
        e["applies_to"]={"box":[1264,1130,1320,1175]}
        e["text"]="The southeast corridor is closed at its east end by a wall line at x 1280, and the short way past it is gone (remark southeast-corridor-closed, E-01). The game map lets the corridor run on a little and fade out: a known difference. Nothing leaves the map here: no exit, name or arrow."
    if e["id"]=="rubble":
        e["for"]=["decorator","reviewer","editor"]
        e["text"]="A heap of fallen blocks lies across the southeast corridor. It has no wall lines on purpose, though svgq drops lists three drops there, and its small slabs of level 1 floor are left out: remark southeast-corridor-closed keeps the corridor and the blocks as they are. It wants a landmark. For the editor: E-01 (walls page) makes a heap that fills a way from side to side a wall line. This one fills most of the width with lower blocks at its north side; whether people get past it is not tested in the game. If they cannot, the wall belongs at the heap."
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False); open(p,"a").write("\n")
open("out/report.md","w").write("""# Report, map 9/14, r0 (regeneration ticket)

The ticket asks for a wall at the end of one corridor. There were no open findings for the cartographer.

## Remarks

- southeast-corridor-closed: done. The corridor's north wall now turns at (1280, 1139) and runs down to (1280, 1165), where it meets the south wall. The short way past it, x 1280 to 1314, is taken out. The corridor's floor and the fallen blocks stay as they were. In the preview the end is closed, with clean corners and no fade.

## Looked at and left

- Nothing else in the drawing changed.
- The fallen blocks have no line, as the remark keeps them. `drops` lists three drops there.
- `lint` lists the two short ends of the warp platform's line, at its steps; they are meant.
- `reach` names the way to 9/13 at (902, 928): that is a door at -16, far above this floor.

## For others

- The handoff entry on the corridor's end now says it is closed. The entry on a fade gap in the hall's side walls is taken out: today's preview shows both walls unbroken.
- decorator: the fallen blocks want a landmark.

## Unsure

- The wall at x 1280 rests on the remark. The 3D view shows an open, black end there with nothing beyond; the collision data the remark names is not in this folder, so it was not checked here.
- Whether people can get past the fallen blocks: not tested in the game. If they cannot, E-01 would put the wall at the heap, about x 1190 to 1226, and not at x 1280. That is for an editor.
- Whether the hall's open middle should stay bare. By the letter of W-11 it could be read as a hole, but the stairs make it a way down.
""")

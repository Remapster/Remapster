import json
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="rubble":
        e["applies_to"]={"box":[1178,1136,1230,1168]}
        e["text"]="The heap of fallen blocks fills the southeast corridor from side to side, so a built wall line (wall-3) closes the way along its west foot: (1201, 1139), (1195, 1154), (1184, 1165) (E-01, F005). The game map draws the way through: a known difference. Decorator: the blocks keep their shapes. Your blocks are not in my folder, so look where the line crosses one; if it reads badly, say so and the line gets another bend. svgq drops still lists two drops inside the heap, east of the line; they need no ledge. For the editor: nobody has tried in the game whether one can scramble over the tilted slab. If one can, the line has to go."
    if e["id"]=="corridor-end":
        e["applies_to"]={"box":[1180,1130,1320,1175]}
        e["meant"]=True
        e["text"]="The southeast corridor behind the heap, to its end wall at x 1280, is a part nobody reaches: its walls (wall-4) are pale on purpose (F-03), its floor stays as it is, and svgq reach calls it an island. The end wall and the missing way past it follow remark southeast-corridor-closed. The game map lets the corridor run on a little and fade out: a known difference. Nothing leaves the map here: no exit, name or arrow."
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
json.dump([{"id":"F005","reply":"fixed","text":"A built wall line, wall-3, now closes the corridor along the west foot of the heap: (1201, 1139), (1195, 1154), (1184, 1165), joined to both side walls. wall-tb9737 and wall-2 end there. The side walls east of it and the end wall at x 1280 are one line, wall-4, with data-unreached=\"1\"; they are pale in the preview. The floor is unchanged. I looked at the heap in 3D from both sides and saw no open way past it. The decorator's blocks are not in my folder, so I set the bend by the heap in the pictures, not by the drawn blocks. The handoff entries rubble and corridor-end have new words.","changed":["wall-3","wall-4","wall-tb9737","wall-2"]}],open("out/replies.json","w"),indent=2)
open("out/report.md","w").write("""# Report, map 9/14, r0 (regeneration ticket)

The ticket and finding F005 ask for a wall line at the heap of rocks in the southeast corridor, with the rest of the corridor pale.

## Done

- F005, the ticket: a built wall line (wall-3) closes the corridor along the heap's west foot, from (1201, 1139) by (1195, 1154) to (1184, 1165). The side walls behind it and the end wall at x 1280 are one line (wall-4), marked as not reached, and pale in the preview. The floor is unchanged.
- southeast-corridor-closed: still kept. The end wall at x 1280 stands, now pale, with nothing drawn past it; the corridor stays. The blocks are the decorator's and were not touched.

## The 3D view

It shows no open way past the heap. From the west, blocks and a leaning slab stand from wall to wall. From the east there is a low space under the slab at the north wall, and no way through it shows. Over the top there is only the tilted slab.

## Looked at and left

- Nothing else in the drawing changed.
- `reach` named the corridor behind the heap as an island: that is meant, and the handoff says so.
- `drops` lists two drops inside the heap, behind the line. They need no ledge.
- `lint` lists the two short ends of the warp platform's line, at its steps; they are meant.

## Unsure

- Whether people can scramble over the slab: judged from the 3D view and the heights, not tried in the game. If they can, the line at the heap is wrong. That is for an editor.
- Whether the line crosses one of the decorator's blocks: they are not in this folder. The line can get another bend.
- The wall at x 1280 rests on the remark. The 3D view shows an open, black end there; the collision data the remark names is not in this folder.
- Whether the hall's open middle should stay bare. By the letter of W-11 it could be read as a hole, but the stairs make it a way down.
""")

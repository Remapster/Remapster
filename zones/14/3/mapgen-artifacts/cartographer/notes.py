import json
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="built-lines":
        e.update(id="natural-ground",applies_to={"box":[850,470,1198,1522]},**{"for":["decorator","reviewer"]},
        text="Changed for ticket-2026-12-31: all walls and floors, with the stage, the stair parapets and the south platform, are now natural (rm-s-wall, rm-f-floor_field). Hall, stage and corridor have the same rough, mottled stone without joints, and the walls are uneven rock; the hall of 14/1 looks the same in 3D. Only the classes changed, no line moved. The inlaid lines in the stage are the one worked thing in the floor.")
    if e["id"]=="machines":
        e["text"]+=" For ticket-2026-12-31: in 3D these side devices and those of 14/1 are the same (rock back, two arms, dark round plate, ring on top, same place beside the stairs). The finished drawing of 14/1 is not in the cartographer's sandbox, so the lines here are unchanged and not compared with it. Decorator: give the plates the drawing they have on 14/1. Reviewer: please compare the outline of back and arms with 14/1 too, and send it back if it differs."
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)

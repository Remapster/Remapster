import json
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
d['hall-well']['text']="The round hall is an open shaft, not the plain disc of the game map. It is drawn as a pit (W-12, which names this shaft): one closed line, ledge-t75f54, with data-pit. Ledges at height 0 stand at the wing mouths, and a bridge runs from the north-east ledge to the ring round the lift. The floor 16 yalms below belongs to map 9/0, so neither it nor its wall under the ledges is drawn here any more. The walkable data has an undrawn surface at about -0.8 across the gap, so whether people can cross it in play is not known."
d['hall-lift']['text']="The lift @090 to map 9/0 stands in the middle of the ring at (1024, 1024). It is plain floor with no outline of its own. By E-10 it needs the label \"Elevator\"; the finished map still said \"Lift\" (F003)."
d['passage-end']['text']="The passage ends at the zone line z090 (x 1360) and fades out straight to the east by x 1396, as on the game map. The data's turn to the north past the zone line is left out on purpose, as are the half-round pilasters. The way past the exit has data-covered=\"no\": the whole passage is roofed, and the game map draws its sides solid to the end, so dashes there would say something that is not so."
h.append({"id":"passage-stairs","for":["decorator"],"text":"The passage climbs by steps that run across the way (F-08); the drawing leaves plain floor. By the surveyor: a flight from x 1224 to about 1328 (0 to 8 yalms), a landing of about 4 yalms, then a second flight up to the corner, which the zone line at x 1360 crosses.","applies_to":{"box":[1216,880,1396,912]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"The three tips now end flat, about 3 px wide, and their sides bend as the traced lines do. The end of ledge-t75f54 now meets wall-t675ca and the rim in one shared point at (1065, 984), and nothing pokes out there in the preview at zoom 7.","changed":["wall-tf40b9","wall-tf060a","wall-tf4a2a","wall-t675ca","ledge-t75f54","floor-8","floor-9","floor-10","floor-11"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 9/1, round r0 (2026-12-27)

The drawing from before the style guide, brought to the guide of today. No feedback from the editors; one finding.

## Changed

- **F001, fixed.** The three wall tips between the wings end flat, about 3 px wide. The ledge's end at (1065, 984) meets the wall in one shared point.
- **The shaft round the lift is a pit** (W-12). It has one closed line along the ledges, the bridge, the ring and the rim (`ledge-t75f54`). The other three ledge lines and the open parts of the rim went into it. The shaft floor 16 yalms below is no longer drawn: it belongs to map 9/0.
- **The dashed arcs under the ledges are gone.** They showed the wall of that lower floor, and crossed the ways out of the wings.
- **The way past the exit has solid sides** that fade out, as on the game map. compose had dashed them because of the roof, but the whole passage has that roof.
- The styles in the file are those of today's `tokens.css`.

## Kept

- The four wings and the passage are as they were. All floor is laid stone, so all walls are built and straight. The sixteen chambers are floor with walls, since people walk through them, and all 17 doors are open at their true width.
- The passage's pilasters and its turn north past the zone line are left out.

## Unsure

- Hole or pit: the data has floor at -16 under the shaft, and it goes on into map 9/0, which would speak for a hole (W-11). W-12 names the shaft round the lift in Pso'Xja as a pit, so that was followed.
- Whether people can cross the gap in play. The walkable data has an undrawn surface at about -0.8 there; the geometry shows a drop of 16 yalms.
- The solid sides past the exit: E-02 can also be read for dashes there.
""")

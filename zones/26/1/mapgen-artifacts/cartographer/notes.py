import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"shaft-pit","for":["decorator","reviewer"],"applies_to":{"box":[954,963,1070,1089]},
"text":"The open shaft inside the ring is a pit (W-12, F007): wall-t2f772 is one closed line round it with data-pit, and compose fills it brown. The bridge seen deep in it belongs to a lower map. Rock on the west side and unseen walls along the stairs and at the south arches keep people out, so it needs no red arrow and nothing drawn in it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"The shaft is one closed rm-s-wall with data-pit=\"1\" now, wall-t2f772, through the same points as before; wall-2 is part of it and gone as a line of its own. compose fills it brown up to the line. In 3D the ring has a rock face on the west side, and stops.geojson has unseen walls at the stairs and the south ledge and no drop into the shaft. The stairs' floor, wall-te0eca and the dashed way at the foot are unchanged.","changed":["wall-t2f772","wall-2"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','a').write('''
# Regeneration run of 2026-12-31, r0

- F007, fixed: the open shaft inside the ring is a brown pit (W-12). The two lines round it, wall-t2f772 and wall-2, are one closed line now, wall-t2f772, with the same points. compose fills it.
- Remark southwest-gate-shut: done in the last run and still in place (wall-22, wall-23, wall-24). floor-4 is kept as changed on master.
- N-02 is about names, so it is left to the decorator.
- Nothing else changed.

## Unsure
- That nobody can fall into the shaft rests on the rock face seen in 3D in the west and on the unseen walls in the data. Between those lines, in the southwest and at the foot of the stairs, the data lists neither an unseen wall nor a drop. Nobody tried it in the game.
''')

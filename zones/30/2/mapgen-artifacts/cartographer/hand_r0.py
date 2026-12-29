import json
h=json.load(open('out/handoff.json'))
gone=[e['id'] for e in h if e['id'].startswith('cut-off-central')]+['central-floor-from-heights','central-land-is-of-this-map','pit-k9']
h=[e for e in h if e['id'] not in gone]
for e in h:
    if e['id']=='two-valleys-closed':
        e['text']+=" Nobody walks on this land (remark central-land-unreached), so it closes no way."
    if e['id']=='pale-lines':
        e['applies_to']['box']=[776,735,1590,1300]
        e['text']="All lines of the central land are pale (data-unreached): the foot and the tops of its cliffs, the terraces, the north edge and the low land round it. They are lines only, with no floor. The open north ends are where the 3D or the game map stops."
h+=[
 {"id":"central-land-no-floor","for":["decorator","reviewer"],"applies_to":{"box":[776,848,1492,1272]},
  "text":"The central land has outlines and no floor, on purpose, after the remark central-land-unreached and F007: nobody walks there. The game map fills parts of it like the islands; that difference is known. The surveyor's central-land-no-floor-data, which says to draw it as reached, no longer holds."},
 {"id":"home-point-1-elsewhere","for":["decorator","reviewer"],"applies_to":{"box":[1094,1167,1126,1199]},
  "text":"The brief lists home point 1 at (1110, 1183). By the remark central-land-unreached it is on 30/1 and not on this map, so no floor holds it here, and it should have no marker or label on this map."},
 {"id":"pillar-k9","for":["decorator","reviewer"],"applies_to":{"box":[1320,1096,1368,1144]},
  "text":"The two closed lines are the edge of an open shaft and the rock pillar in it. They are no longer marked as a pit and get no fill, as there is no floor round them."},
]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"floor-1 to floor-5 are out. wall-1 to wall-6, wall-17 and wall-18 have data-unreached=\"1\", and wall-6 has no data-pit any more. No outline moved. The tone of the islands: looked at again and left as it is. Its three heights come from the walkable data, which never had the central land, so they are the same as before (main floor -21.18), and the islands look exactly as before in the preview.",
 "changed":["floor-1","floor-2","floor-3","floor-4","floor-5","wall-1","wall-2","wall-3","wall-4","wall-5","wall-6","wall-17","wall-18"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Riverne - Site #A01, map 30/2: cartographer, r0

This run changes one thing: the central land steps back, as nobody walks there.

## Remark and finding
- central-land-unreached and F007: done as asked. floor-1 to floor-5 are out; wall-1 to wall-6, wall-17 and wall-18 are pale (data-unreached); wall-6 is no pit any more. No outline moved.
- Nothing else in the drawing changed. Compared before and after, the preview differs only inside the box of the central land; the 16 islands are the same.
- Tone: looked at again, no heights set. mapgen takes them from the walkable data, which never had the central land, so the main floor stays at -21.18 yalm.
- My refusal of F007 in the last run is overtaken by the tries in the game client.

## Handoff
- Taken out: the five entries on floor cut off on the central land, the one on its floor taken from the heights, the open question on whose land it is, and pit-k9.
- New: central-land-no-floor, home-point-1-elsewhere (no marker for it on this map) and pillar-k9. pale-lines and two-valleys-closed are brought up to date.

## Known differences from the game map
- The game map fills parts of the central land like the islands. Here it has lines only.
- Two short valleys on it, at (1055, 1047) and (1190, 1120), are closed after the 3D, where the game map draws a way through.
- Not drawn, as on the game map: the loose floating rocks, the land around (600, 840) and the lone floor tile at K-7.
- The islands follow the edge of their grass, outside the walkable data where the rim slopes.

## Unsure
- The small dark dots where pale lines meet (F005, for compose) can now also show where wall-17 and wall-18 meet their neighbours, as those lines are pale too.
- The two zone markers at (636, 940) and (1764, 1105) lie on no drawn floor. The brief lists no exits.
''')

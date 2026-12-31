import json
h=json.load(open('out/handoff.json'))
k={e['id']:e for e in h}
p=k['table-2-middle-room-pillar'];p['id']='table-1-middle-room-pillar';p['text']=p['text'].replace("Row 2 of","Row 1 of")
q=k['table-3-north-room'];q['id']='table-2-north-room';q['text']=q['text'].replace("Row 3 of","Row 2 of")
new=[
{"id":"raised-way-open","for":["decorator","reviewer","editor"],"applies_to":{"box":[966,980,1206,1004]},
"text":"The raised middle way is open at both doors, _3u4 (987,992) and _3u3 (1176,992), as the remark raised-way-doors-open asks. wall-54 of the original, across the way at x 1176, is left out on purpose, and the floor past the gate (floor-13) stays. At _3u4 the 3D view shows a grille across the way; the game lists it as a door, so it is drawn open (E-01). For the editor: does it open for players in the game? The faint line at x 985 is the edge of the low walk under the way (wall-30), no wall across it."},
{"id":"ring-grilles","for":["decorator","reviewer"],"applies_to":{"box":[990,840,1006,1144]},
"text":"The four short walls at x 998 across the low walks (wall-49, wall-50, wall-51, wall-52) came over from the original. The 3D view shows a grille from side to side at each here too, and the brief lists no door there, so they stay (E-01)."},
{"id":"north-low-walk-island","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[998,874,1116,983]},
"text":"The low walk inside the ring at the north-east, 4 yalm under the raised hall, with the north side room: people drop into it over ledge-9, and the grille at wall-50 shuts its west end. It is the mirror image of the one at the south-east, which the approved original has too. No way out of it is known from the data."}]
h=new+[k['east-alcoves-closed'],p,q]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Castle Zvahl Baileys [S], 138/2, round r0

The drawing is unchanged in this run. It already holds what the original (161/2) changed, and what differs here is right as it stands.

## Remarks

- **raised-way-doors-open**: done, nothing had to be moved. No wall line crosses the raised way at x 986 to 987 or at x 1176. The floor east of the gate (`floor-13`, x 1176 to 1206) is there and joins the map's floor. The faint covered edge from (985,986) to (985,998) is there (`wall-30`). All three also show so in the preview.

## Checked

- `wall-54` of the original, across the way at x 1176, is not brought over: the remark says it is wrong here.
- The four short walls at x 998 across the low walks (`wall-49` to `wall-52`) came from the original. The 3D view shows a grille at each here too, and no door is listed, so they stay.
- The two side ways at the east (I-8) stay closed: the 3D view again shows a solid wall across each at x 1152.
- The brief's table has two rows now. The pillar in the middle room and the crates and jar in the north side room are too small to draw.
- `finish` names three drops in the side rooms (H-7, H-9), up to 2.6 yalm: the first lies at the crates; all three are inside the rooms and stay undrawn.
- `finish` names the low walk at the north-east as cut off. People drop into it, as into its mirror image at the south-east. It is marked as meant in the handoff.

## Unsure of

- At door _3u4 (987,992) the 3D view shows a grille across the way. It is drawn open, as the remark says; whether it opens for players is for an editor to check in the game.
- The game map draws both east side ways open to about x 1180, and the markers map_a and map_b lie just behind the walls there (finding F001, for the data). I followed the geometry.
- How people leave the two low walks inside the ring on the east side is not known from the data.
""")

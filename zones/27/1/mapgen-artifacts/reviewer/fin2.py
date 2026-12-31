import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['J-11']="way to Tavnazian Safehold is open and fades out, the arrow starts at its end and the name stands clear below it"
d['summary']="The map is clean and every way can be followed. The small hall's gutter and the southern channel are ponds now, and the ladder doorway has one clear ledge. Only blemishes are left: the ladder has no red arrow, and four short walls end square."
d['remarks']={"cartographer:hollows-with-water":"followed"}
d['new']=[{"role":"decorator","cell":"F-6/c3","box":[766,766,790,790],"ids":["rope-ladder"],"severity":"low","category":"design",
"title":"the climb at the rope ladder has a picture and no red arrow",
"text":"rope-ladder is a small picture of a ladder on the hall's side of ledge-1, a drop of 6 yalm between the tunnel and the round hall. E-09 gives a climb that players go up and down the red two-way arrow across its edge, with no picture of what they climb. The 3D view shows a rope ladder from the hall floor to the tunnel, but the data does not prove that people can climb it: stops.geojson has only a drop to the south-east with no way back, and it knows no ladders. Right is rm-two-way across ledge-1 in place of rope-ladder, made small for the doorway (L-06). If it turns out that people can only go down, it is rm-one-way, pointing south-east. If neither can be settled, say so in the handoff for the editor."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"There is one ledge between the jambs, from (769, 777) to (777, 769), with the tunnel floor right up to it and no floor behind the jambs. It lies on the drop in the height map."},
{"id":"F002","status":"open","why":"The free ends of ledge-t7ee48, ledge-ta9267, wall-1 and wall-2 are still square at full width. This is for compose and holds nothing up."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 27/1

The map is clean. The remark hollows-with-water is followed: the basin in D-4 is a pond up to its line, with no brown and no floor inside. F001 is fixed. Two low findings are left: the ladder without a red arrow (F-6, new) and the square ends of four short walls (F002, J-10 and G-7).

## Routes

- Tavnazian Safehold to the round hall, by J-11, J-10, I-10, I-9, H-9, H-8, G-8, G-7: clear. The way leads through the water of the channel; steps and a light shore line show the way in at both ends.
- The channel to its three dead ends, by H-7, F-9 and G-10: each ends at a plain wall, as on the game map.
- Entrance hall to its north side, J-10: closed by a wall at the shut gate. Nothing suggests a way on.
- Round hall to the passage to 27/2 in the east, by F-6, F-5, E-5, E-4, F-4: open. The ladder shows the way up, but has no red arrow; raised.
- Passage in the east to the passage in the west, by E-4, D-4, D-5, C-5, C-4, B-4: open. People pass the pond in the small hall on its north and west side.
- C-5 to the dead end in C-6: closed by a wall, as the data ends there.

## Unsure of

- **Rope ladder**: nothing in the data proves that people can climb it. Somebody has to try it in the game to choose between the two-way and the one-way arrow.
- **Channel as water**: the brief's data has deep water there. The 3D view and the game map show none, and Bev's remark names only the basin in D-4. I judged the channel by W-12.
- **Two short ends of the gutter**, at (507, 476) and (483, 515): the brief lists them as water, 5 and 4 square yalms. They are left out as too small (W-08), and I agree.
- **Square wall ends**: wall-1 and wall-2 stand on both sides of a doorway, so W-10 may want them at full width.
- **Height tone**: the north-west tunnels lie 6 yalm above the rest with the same tone. H-01 allows it on a map with so little height.
- **Passages to 27/2**: both are open here. The drawing of 27/2 is not in this folder, so I could not compare them.
""")

import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its original and shows what this zone closes: the palace, the hall's upper corridor and side rooms, the three embassies, the south gate and the lifts all end at a wall, with their names gone. The one fault found is that the only way out, to Ru'Lude Gardens, has no name.",
"remarks":{},
"coverage":{
"S1":"The palace door is shut in the 3D view; the front wall is closed, the gold shape stays without its name (N-15). The three steps before the door are there. Clean.",
"S2":"The gallery's north door is shut in the 3D view and the wall at y 798 closes it. The upper corridor's slab is still in the data (y 749 to 806, about 4 yalms), but only behind that door, so it is rightly left out (E-11) and the lower corridor has solid walls. The four new stair lines lie on the treads of the texture. The east vestibule ends at a shut door; its gold block stays by N-15.",
"S3":"The west vestibule ends at the gold block, the mirror of the east side, where the 3D view shows a shut door. The gold stays without a name (N-15). Clean.",
"S4":"The embassy rooms under the plaza are gone, the plaza with its beds is as in the texture. The porch under the balcony is closed by its dashed line. Clean.",
"S5":"South porch: shut door in the 3D view, closed. South gate: the wall stands on the unseen wall at y 1365 and at the end of the walkable floor; nothing drawn behind it. Lifts: two alcoves with solid backs, gold as on the original, no name or arrow. Clean.",
"S6":"The Windurst embassy's rooms and name are gone; its porch has a shut door in the 3D view and is closed. The balcony, bed and stairs are as on the original. Clean.",
"whole":"Beside the original only the listed places differ, and the texture shows no other way, wall or building that changed. No exit arrow is left over. The only exit, at 810,1118 in F-9, has no name: raised. The lint, reach, leader and label lines are those of the approved original; the drops beside walked floor lie at the auction counter, the palace steps and the outer walls under the plaza, none on a way that changed."},
"new":[{"role":"decorator","cell":"F-9","box":[738,1104,858,1202],"ids":[],"severity":"medium","category":"missing",
"title":"The only exit, to Ru'Lude Gardens, has no name",
"text":"The brief's table of exits has one way out, to Ru'Lude Gardens at (810, 1118), set by hand, on the lower floor by the auction house. Nothing on the map says so: a player sees a dead end there and finds no way out on the whole map. N-02 asks for the zone's name, small and pale, beside a teleport to another zone, and takes the places from that table; no zone line is needed. Right looks like: a label of type door, \"Ru'Lude\\nGardens\", close by, with no exit arrow and no opening in the wall. A box at about 740,1144 to 828,1198, just below that floor, crosses nothing and keeps a little over 1 px from the lines round it; labelspot finds it with --clear 1, not with 3. If the 3 px of N-06 must hold, put the name farther out with a leader to 810,1118 (N-03), for example in the free paper near 612,1217 to 700,1271, inside the pale platform, or near 838,1285 to 926,1339, and choose the one whose leader crosses least. The pale platform and pillar-4 keep their shape."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, 297/0 Dynamis - Jeuno [D]

One finding, for the decorator (medium): the only exit, to Ru'Lude Gardens (F-9), has no name.

## Routes

- Exit (F-9) to the Quadrangle, by F-9, G-8, H-8: up the stairs, clear. The exit itself is not marked: raised.
- Quadrangle to the palace, by H-8, H-7, H-6, H-5: through the hall's lower floor and the corridor with its new steps; ends at the palace's front wall. Clear.
- Hall gallery, H-7 to H-6: up the stairs, ends at the shut north door. Clear.
- Hall to its two side vestibules, G-6 and I-6: each ends at a shut door. Clear.
- Quadrangle to the lower court and the three porches, H-8, H-9, G-9, I-9, H-10: each porch is closed under its balcony. Clear.
- Quadrangle to the lifts, I-8, I-9, I-10: down the stairs, ends at the gold recess. Clear.
- West plaza to the south gate, G-9, G-10, H-10, H-11: closed at the unseen wall. Clear.

## Unsure

- Whether N-02 (teleports) is meant for a Dynamis exit that is set by hand and not exact. I read it so, as the rule points to the brief's table of exits. An editor may decide otherwise.
- The gold blocks beside the hall: N-15 keeps the shape, E-11 would leave out what lies behind a shut door. I accept N-15.
- The handoff calls the hall's upper corridor gone. Its floor slab is still in the data, but behind a shut door; the drawing is right either way.
- There is no game map for this map, so landmarks were compared with the original and the texture only.
""")

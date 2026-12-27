import re,json
p='out/drawing.svg';t=open(p).read()
a='A58,58 0 0 1 '
for via in ('966,1024 971,1000','1024,966 1048,971','1082,1024 1077,1048','1024,1082 1000,1077'):
    s=' '.join(a+q for q in via.split())+' '
    assert t.count(s)==2
    t=t.replace(s,'')
open(p,'w').write(t)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='southwest-wing-from-game-map':
        x['text']+=" By the style guide of today it stays: it is the way past the open arch, drawn as far as the game's map draws it (E-02), not floor made up (F-04). It is solid up to y 1344, since the double room is a place on the game's map and not a mere stub."
    if x['id']=='doorways-measured':
        x['text']+=" R-06 of the dungeon page asks for the same."
h.append({"id":"nothing-to-fill","for":["decorator","reviewer"],"applies_to":{"box":[836,836,1212,1212]},"text":"There is no hole, pit, drop, water or stairway on this map, so nothing is marked as one. The ring in the round hall and the low steps in the rooms are about 0.3 yalm and have no line (W-05, H-04). The four blocks inside the loops and beside the rooms are solid, not holes."})
h[-1]['text']=h[-1]['text'].replace("The four blocks inside the loops and beside the rooms are solid, not holes.","The three blocks inside the corridor loops are the land between the walls, not holes.")
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Pso'Xja 9/9, regeneration run of 2026-12-27, round r0

The drawing was checked against the style guide of today. Its shapes already fit, so no wall or floor was moved.

- Ticket (style guide of today):
  - Walls: all built, straight, 3 px, on laid stone (W-01). They join at the corners. Half columns are left out (W-07).
  - Floors: laid floor, one level, no tones needed. The low steps have no line (W-05, H-04).
  - Exits: the south room's west arch is open; the 3D view shows an open arch (E-01). The corridor to Beaucedine Glacier runs on as far as on the game map and fades (E-02).
  - Holes and pits: the data has none here, so nothing is marked.
  - Labels are the decorator's.
  - Changed: the style block in `drawing.svg` had old widths and colours; it now has the values of `tokens.css`. No class this map uses was among them, so the drawing looks the same.
- Remark cartographer:narrow-doorways: already done, and measured again. All nine doorways are 10 px wide with walls beside the opening: two on each of the three loops, one each at the north, east and west square rooms. The south square room has no narrowing in the data. The southwest wing has no data here.
- Left out on purpose: the traced line across the west arch (wall-t3cce4).
- Known difference from the game map: the round hall is open at its four arms, where the game map closes the circle.
- Tried and undone: arcs of the round hall in shorter pieces. compose draws them as short straight pieces either way.

Unsure:
- Whether the southwest wing should stay. This map's data has nothing there; F-04 would leave it out, E-02 lets a way past an opening follow the game map. I kept it, because the game map shows it and it leads to the map's only named exit. Its position is good to about 2 px, and it may have narrow doorways that this map's data cannot show.
""")

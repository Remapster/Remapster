import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the game map and the data: every tunnel, both loops, the chambers and the chasm are there, all walls join, and all eight passages and the door inside are open. Two things are off: the floor has one tone although the ways climb about 30 yalm, and the passage sides are dashed at four passages and solid at the other four."
d['new']=[
{"role":"cartographer","cell":"F-11/a2","box":[580,570,1470,1565],"ids":["floor-1","floor-5","floor-6","floor-10"],"severity":"medium","category":"design",
 "title":"The floor shows no height: one tone from 38 to 70 yalm",
 "text":"In the finished map the open floor has the same colour (#eac883) at every place I sampled, though the heights differ much: about 39 yalm in the north tunnel (1024, 720) and at (1280, 1120), 50 in the eastern end chamber (1440, 1408), 57 in the western loop (705, 1320), 60 in the west round chamber (842, 1450) and 70 in the western end chamber (606, 1536). H-01 and H-02 ask for lighter tones on higher floor, and for a long ramp that goes from shade to shade. `mg tone` has no point set: main floor 41.81, highest 101.81, 15 yalm a step, while the highest floor here is 77.74. Right would be: the north and east tunnels plain, and the climb over the chasm, the west tunnels and the western end chamber lighter step by step. Set the highest point near the real top of the floor, about 78, and keep the main floor near 42. By the present points the 60 and 70 yalm chambers should be a step lighter already and are not, so the cause may be in compose: if the tone stays flat after the change, say so in a handoff for the editors. Also in: E-12, F-8, F-9, F-10, G-7, G-11, K-11."},
{"role":"cartographer","cell":"G-4/c4","box":[887,539,905,575],"ids":["floor-2","floor-3","floor-12","floor-14"],"severity":"low","category":"design",
 "title":"Four of the eight passages have dashed sides, the other four solid ones",
 "text":"The sides past the cut are dashed at floor-2 (896, 576), floor-3 (1024, 576), floor-12 (1120, 1120) and floor-14 (1280, 1344), and solid at floor-4, floor-8, floor-9 and floor-13. All eight are the same kind of passage, a tunnel through rock behind a door, and the 3D views at (1024, 585) and (1050, 800) show no difference. A player may take the dashed ones for something else. One kind of thing has one style (Z-01), and in a dungeon the way runs on with its walls fading (E-03). Put data-covered=\"no\" on floor-2, floor-3, floor-12 and floor-14, so that all eight are solid. Also in: H-4, I-9, J-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 63/8, Lebros Cavern

All 34 cells were looked at. Two findings, both for the cartographer: the floor shows no height (medium), and the passage sides are drawn in two ways (low).

## Unsure

- **Flat tone.** The cause may be compose and not the three heights: by the points in use, floor at 60 and 70 yalm should already be a step lighter. I could not test this here.
- **Passage sides.** Solid is my choice, after E-03. E-02 would also allow dashes at all eight, as rock lies over every one.
- **The chasm.** The game map draws the hall as one plain space, the map shows brown pits with two ways between them. The heights and the texture bear the ways out, so I raise nothing.
- **Drops.** The check lists 111 drops with no line beside walked floor, up to 3.5 yalm. I read the 17 tallest in the list by position, not each one in a picture: they lie at the foot of tunnel walls, at the doors, or on a ledge left out on purpose. The other 94 I did not check one by one.
""")

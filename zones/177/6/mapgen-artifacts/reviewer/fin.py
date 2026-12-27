import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small rock dungeon of three round halls, joined corridors and four small rooms, true to the data and close to the game map. Every way is open, the walls join, and the stairs in the south are real. Only two blemishes remain."
d['coverage'].update({
"I-9":"south-east arc of the middle hall is closed; the passage to 177/1 is open and fades out; a sliver of paper at its east wall, raised",
"H-10":"the west half of the stairs: steps are there in 3D and in the texture, so stairs and not a ramp (F-08); the way in at y 1216 is open; the inner ends of the lines crowd, raised",
"I-10":"the east half of the stairs up to the passage, walls joined, no line across the way; the rock shelves are rightly left out; the inner ends of the lines crowd as in H-10"})
d['new']=[
{"role":"decorator","cell":"H-10/d2","box":[1046,1250,1130,1264],"ids":["stairs-ramp-%d"%i for i in list(range(10,17))+list(range(25,32))],
"severity":"low","category":"design","title":"Stair lines crowd at the inner bends",
"text":"In both bends the inner ends of these lines are about 2 to 4 px apart, where F-08 asks for 4 to 6 px, so they run together into a darker patch at the inner wall. The stairs themselves are right. Right looks like: fewer lines in each bend, still fanned round the corner, with about 4 px between them at the inner wall. Also in: I-10."},
{"role":"compose","cell":"I-9/c4","box":[1165,1205,1169,1213],"ids":["floor-2"],
"severity":"low","category":"correctness","title":"Sliver of paper inside the passage's east wall",
"text":"Between the floor of the passage and its east wall, at about (1167, 1210), a sliver of bare paper under 1 px wide shows on the inner side. The floor keeps its own corner there while the wall line is rounded. Right looks like: the floor's edge runs exactly along the wall line (W-01)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 177/6

The map is usable as it is: two findings, both low.

Unsure of:

- **Stairs in the south.** The surveyor and the cartographer call the U a smooth ramp, the decorator drew stairs. The 3D view and the texture show steps from wall to wall, so I side with the decorator.
- **The four small rooms.** Each lies behind a door, but the data does not keep them apart, so they are floor with walls (R-02). On the game map they are round; the drawn crosses follow the data (M-03).
- **The light disc in the south-west hall.** It is laid tile in the data and is drawn in the laid colour (F-01). The game map does not show it.
- **Gate _mxq.** The doors check lists it as "no line". The corridor itself is the opening and the way is open, so I raise nothing.
""")

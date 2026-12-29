import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean, simple map: every corridor, chamber and hall of the game map is there in its true shape, the walls join, and all eight doors and the passages are open. Two blemishes in the long hall are left: low steps at the top of the ramp are not drawn, and the two drop lines beside the ramp are cut off square. The empty decor and labels are right, as the game map has no landmark, water or name here."
d['coverage'].update({
 "G-9":"ramp and its two drops as in the data; the drop lines end square, and the low steps south of the ramp are missing (both raised); lint's two loose ends are where the drops run out; the slanting walls are solid blocks in 3D, so the corners behind them are rightly bare",
 "H-9":"corridor to the south passage and the hall's cut corners follow the data; the steps raised in G-9 reach the hall's east wall here",
 "H-10":"south passage (door _pm0) open and fading, walls join"})
d['new']=[
 {"role":"decorator","cell":"G-9/c2","box":[890,1122,966,1143],"ids":[],"severity":"low","category":"missing",
  "title":"The low steps at the top of the long hall's ramp are not drawn",
  "text":"South of the ramp a low flight runs across the long hall in a zigzag. At its two ends, by the side walls, it lies at x 890 to 896 and x 960 to 966, y 1123 to 1131; from there it slants inward. The floor climbs there from 168.0 to 169.4 yalm (measured at x 893 and x 963), and the texture map shows a band of plain stone with lines across the climb exactly on the rise, unlike the tiles of the ramp. By F-08 such lines mean stairs. The handoff climbs-are-ramps speaks of the ramp and the corridors, and is right for those, but does not cover this band. What right looks like: two or three thin stair lines along the band, following its slant, from side wall to side wall as far as the rise can be made out; toward the middle of the hall it is only about 0.5 yalm high and may be left out. A second band behind it, at y 1137 to 1140, rises only about 0.5 yalm and needs nothing. Also in: H-9."},
 {"role":"compose","cell":"G-9/c2","box":[900,1098,956,1130],"ids":["wall-taad7e","wall-t2388c"],"severity":"low","category":"design",
  "title":"The two drop lines beside the ramp are cut off square",
  "text":"wall-taad7e ends at (905, 1126) and wall-t2388c at (951, 1126), both in the open floor where the drop runs out. By W-10 a line that ends in the open tapers to a point, but in map.svg both keep their full width to a square end. They are no sides of a door or opening. Right would be the usual taper over the last 28 px. The lines themselves are in the right place."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 275/9, Outer Ra'Kaznar [U1]

The map matches the data and the game map. Two findings, both low: one for the decorator, one for compose.

What I am unsure of:

- **Low steps in the long hall.** The texture has lines across the climb and the floor rises 1.4 yalm there, so F-08 makes them stairs. In the game's shapes the band is a smooth slope, and the game map draws nothing. An editor may prefer to leave them out.
- **Square ends of the two drop lines.** I do not know why compose left them without a taper. It may take the two facing ends for the sides of an opening.
- **Slanting walls and pedestal points.** The game map draws both halls as plain rectangles. The 3D view shows solid blocks and pedestals there, so I agree with the drawing.
- **Corridor width.** The corridors are 14 px wide, the floor in the texture map 18 px. I accept the cartographer's reason, that the floor runs on behind the walls. I saw the thin raised lines along both sides in the height map, but did not measure each corridor.
- **Side strips.** The data does not say whether people can step off them onto the ramp, so I ask for no one-way arrow.
""")

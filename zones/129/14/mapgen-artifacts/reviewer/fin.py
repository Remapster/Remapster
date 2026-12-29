import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small cave of three chambers and four tunnels, true to the floor and the height map and close to the game map. Every way is open, the five chasms read as pits, and the four passages fade out. Only one blemish at the tip of a chasm, made by compose."
d['coverage'].update({
"H-9":"hall, chasms wall-1 and wall-3 and both shelves fit the height map to within a few px; the narrow ridges between the small shelves are left out, which W-07 allows; the shelves are darker than the hall. A small knob at the tip of wall-3 is raised",
"I-9":"the passage to 129/10 is open and fades out; the hall's east wall fits the floor",
"H-10":"chasms wall-4 and wall-tf2ed5 and the shelf cut in two by the tip fit the height map; no red arrow on the shelves is right: its head would lie in the pit and the shelves lead nowhere",
"I-10":"tunnel to 129/15 follows the data, door _llm is open, the way past bends as the zone goes on"})
d['new']=[{"role":"compose","cell":"H-9/d2","box":[1072,1147,1084,1158],"ids":["wall-3"],"severity":"low","category":"design",
"title":"The tip of chasm wall-3 ends in a small square knob",
"text":"At the northeast tip of wall-3, near (1079, 1151), the finished map shows a small square knob, cut off at a slant, beyond the point where the two sides meet. In drawing.svg the outline has one plain point there, at (1080, 1151). In map.svg the two sides cross just before it, and the pit's fill has tiny loose pieces there. Right is a rounded tip, as at the other end of the same chasm, near (1054, 1205)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 129/14

The map is sound. One low finding, for compose: a small knob at the tip of chasm wall-3.

Unsure of:

- **No red arrows at the shelves (E-09).** The three shelves beside the chasms lie 2 to 4 yalm down, and people cannot climb back. I agree with the decorator that no arrow fits: the small one is 73 px long, the shelves 6 to 12 px deep. An editor may see it otherwise.
- **How far the chasms run behind the wall.** They are closed to a point just past the narrow place. The game map has only short cracks there, the data wide caverns. I took the cartographer's choice as right.
- **Small shelves drawn as one.** On the west and the east side of the hall, a ridge of about 3 yalm between two shelves is left out.
- **Pit, not hole.** I saw only black bottoms, in this map's data and from above in the whole zone. I did not check the floor under each chasm on every other map.

The drops the tool lists beside walked floor are short, 1.5 yalm at most, at the standing rocks and small bumps, or are the ridges above. The door it flags, _ll3, is open: only the tunnel's side wall touches its box.
""")

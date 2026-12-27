import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['J-11']="way to Tavnazian Safehold is open and fades out, the arrow starts at its end and the name stands clear below it"
d['summary']="The map is clean and easy to follow: every way is open, the shapes match the data and the game map, and the added tunnels to 27/2 are right. Only two blemishes are left, at the rope-ladder doorway and at the ends of four short walls."
d['new']=[
{"role":"cartographer","cell":"F-6/c3","box":[762,760,784,784],"ids":["ledge-1","wall-3","wall-4"],"severity":"low","category":"readability",
 "title":"ledge and door jambs make a double line at the rope ladder",
 "text":"ledge-1 runs some 5 px behind the short jambs wall-3 and wall-4, with slivers of floor between them. At normal size the doorway is a dark knot and looks shut. In the texture and the height map the jambs are solid stone with no floor behind them, and the 6 yalm drop lies between them, from about (769, 777) to (777, 769). Right is one ledge there, between the two jambs, with no floor showing behind them, and the tunnel floor reaching up to it. The ladder then starts at that ledge; its place on the hall's side is right."},
{"role":"compose","cell":"J-10/b2","box":[1258,1244,1302,1273],"ids":["ledge-t7ee48","ledge-ta9267","wall-1","wall-2"],"severity":"low","category":"design",
 "title":"short walls that end in the open are cut off square",
 "text":"The free ends of ledge-t7ee48 and ledge-ta9267, at (1262, 1269) and (1298, 1269), are square at full width. W-10 wants a wall line that ends in the open to taper to a point. All four lines are about 21 px long, shorter than the 28 px compose tapers, which may be why. Also in: G-7, the hall ends of wall-1 and wall-2 at (861, 887) and (887, 861), if they do not count as the two sides of an opening."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 27/1

The map is clean. Two findings, both low: the crowded rope-ladder doorway (F-6) and square ends on four short walls (J-10, G-7).

Unsure of:

- **Rope ladder**: the 3D view shows it hanging from the tunnel to the hall floor. The data does not prove that people can climb it. If they can only go down, the doorway needs a red arrow (E-09).
- **Dry channel**: the data flags the southern channel and the small hall's gutter as water. The 3D view shows bare stone and the game map no water, so I agree with drawing both dry.
- **Height tone**: the north-west tunnels lie 6 yalm above the rest but have the same tone. With so little height on the map the style guide allows it (H-01), so I raised nothing.
- **Square wall ends**: wall-1 and wall-2 stand on both sides of a doorway, so W-10 may want them at full width. That is for the editors to say.
- **Passages to 27/2**: both are open here. I could not compare them with the drawing of 27/2, which is not in this folder.
""")

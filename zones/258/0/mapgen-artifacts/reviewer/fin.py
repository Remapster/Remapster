import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now shows only the halls, rooms and tunnels of the game map, in the shapes of the data. All five exits are open and named, the tunnels to left-out halls end in a wall at the gate where the game map has its bar, and the channels are water throughout. One small point is left: the name of one exit ends close to the arrow of another."
K='cartographer:'
d['remarks']={
K+'only-the-game-maps-halls':"followed: every hall, room and tunnel of the game map is there and no other; sixteen tunnels end in one wall at the game map's bar; the five exits stay",
K+'out-north':"followed: nothing is drawn in rows 2 to 4; only the tip of the crossing at 1784,584, which the game map shows, touches the box's lower edge",
K+'out-hall-h11':"followed: the lone hall is gone, only the exit's name and arrow stand near there",
K+'out-arena':"followed: the round arena, its way in, its water and its stairs are gone",
K+'out-east':"followed: no hall, tunnel or channel is left at the east edge",
K+'out-middle-west':"followed: nothing is drawn in the box",
K+'out-middle-east':"followed: nothing is drawn in the box; the tunnels from the east end at x 1400",
K+'out-row5-west':"followed: nothing is drawn in the box",
K+'out-row5-east':"followed: no hall or tunnel is left, only the name of the exit stands there, as on the game map"}
d['new']=[{"role":"decorator","cell":"I-5/d4","box":[1033,612,1345,701],"ids":["exit.zone_line:z764"],"severity":"low","category":"readability",
"title":"Western Adoulin ends beside the arrow to Eastern Adoulin",
"text":"The arrow of the exit at 1472,620 has its tip at about 1340,620. The end of Western Adoulin (exit at 944,748) lies about 45 px below that tip, nearer than its own name Eastern Adoulin, about 55 px above it. So the arrow can be read as leading to Western Adoulin. The game map has the two names in the same way, so this is only a blemish. Better: Western Adoulin about 70 px farther left, centred near x 1113 (offset x 169 in place of 239), at the same height. It then stands over its own arrow, still between the grid lines y 576 and 704 and within 80 px of its printed place (N-10)."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"the halls at the east frame are left out by the remark only-the-game-maps-halls; no water or wall reaches the frame any more"},
{"id":"F002","status":"fixed","why":"the editors decided that only the halls of the game map are drawn, so nothing is cut off by the east frame any more"},
{"id":"F003","status":"fixed","why":"the parts nobody reaches, with their pale lines, are gone at C-6 and H-11; no pale line is left on the map"},
{"id":"F004","status":"fixed","why":"the name is on one line at y 657 to 701, whole between the grid lines y 576 and 704"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 258/0 Rala Waterways

All 69 cells of this review were looked at. The nine new remarks are followed, the four earlier findings are fixed. One new finding, low, for the decorator.

## Unsure of

- **Open gates.** The game map draws a bar across the tunnels at 440,1004, 632,812 and 1784,1068. The map leaves the way open there. I took this as right: halls that stay lie on both sides, and people walk through. The remark asks for closed ends only toward halls that go away.
- **Crossings at 1784,620 and 1784,1004.** The game map draws a plain cross. The data has a bridge over a lower way, and the map shows that. At 1784,620 only a short piece of the lower way is left, with a wall at both ends and no way to it on this map. It stays because the game map shows it.
- **Western Adoulin near the other arrow (H-5, I-5).** The name stands where the game map prints it, but its end is nearer to the arrow of Eastern Adoulin than that arrow's own name. I raised it as low, since the game map has the same.
- **Water.** The data flags only small parts of the channels as water. The fill follows the game map, which colours them green.
- **Tool lines I did not raise.** The doors tool reports closed gates (meant, by the handoff closed-gates), doors in halls that are left out, and the five open gates. The drops I checked, in the hall at 536,1100, are shelves with crates; the largest three lie in left-out halls. I did not check each small one in the list.
""")

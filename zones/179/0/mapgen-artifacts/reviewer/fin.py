import json
p='out/review-delta.json'
d=json.load(open(p))
d['coverage'].update({"I-12":"Rim closed, corners joined, mirror of G-12.","I-13":"Rim closed, in place."})
d['coverage']['H-8']+=" The corridor north of it is drawn narrower than it mostly is: raised as low."
d['summary']="The arena, its rim, the pillars, the stairs, the landing and the south platform are all there, in their true place and easy to read. Every way is open and nothing crosses one. One blemish is left: the way north is drawn narrower than it is for most of its length, which leaves a small jog before the door."
d['new']=[{"role":"cartographer","cell":"H-8/b4","box":[1000,380,1048,1090],"ids":["wall-t6ac8e","floor-1"],"severity":"low","category":"correctness",
"title":"The way north is drawn too narrow and has a jog before the door",
"text":"wall-t6ac8e runs at x 1008 and 1040, 32 px apart, and jogs out by 4 px at y 1057 to the 40 px of the door. The walkable floor is about 41 px wide, x 1004 to 1045, along nearly all of the way; only the short piers between the niches, about 14 px long every 72 px, narrow it to about 1011 to 1036. The jog of 4 px, about half a yalm, stands for nothing a player sees (W-07). Right: run both sides straight at x 1004 and 1044 from y 384 to 1086, with the end wall at y 384 between them, and take the floor along. The piers stay left out. Also in: H-3, H-4, H-5, H-6, H-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 179/0, Stellar Fulcrum

One low finding: the way north is drawn 32 px wide, though its floor is about 41 px wide for most of its length.

## Routes

The map has no exit, passage or named place, so the walk starts on the arena floor.

- Arena floor to the landing, H-11, H-10, H-9: the stairs are open at the foot and at the top, and read as stairs. Nothing raised.
- Landing through the door to the end of the way north, H-9, H-8 to H-3: open at the door, closed by a wall at the end. Raised: the width of the way and the jog before the door.
- Arena floor to the south platform, H-11, H-12: open at the stairs; the disc reads as a landmark on the floor. Nothing raised.
- Round the arena along the rim, G-9 to G-13, H-13, I-13 to I-9, with F-11 and J-11: closed all round, and the six pillars can be walked round. The raised corners beside the landing have bare paper and a closed line. Nothing raised.

## Unsure

- Whether players can walk in the way north. The data calls it doubtful, because of the door. It is drawn at full strength; if nobody gets there, its walls need the paler lines of F-03. The handoff north-way asks the editor.
- Whether the north end of that way is an exit. The data has none there, so the closed wall is right by E-01, but the subtitle "Entrance" suggests that people may come in on this map. An editor who knows the zone should say.
- Whether the zone's second map, 179/101 (Arena), has the same shape. If it does, both need the same drawing (T-07). This folder has no data of it.
- There is no game map, so landmarks could be checked only against the texture and the heights.
""")

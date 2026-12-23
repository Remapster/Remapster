import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave reads well: walls are closed and follow the rock, every chamber, passage and the rock bridge is open, and the shape agrees with the game's map. Only small blemishes are left: the fill of the two pits, the pools at the south end that stop short of the wall, and nicks where two wall pieces meet."
c=d['coverage']
c['G-9']="chamber closed and open to the north; pools 10, 12 and 14 stop short of the wall; the drops listed here are corals and plants on the floor; no wall drawn for the burrows, rightly"
c['E-8']="both passage walls run on and join; the rock point at d4 is in the texture too; clean"
c['F-8']="way between the chambers is clear; pool 6 lies against the wall as in the texture; nicks at the wall joints (756,1053) and (782,1022)"
c['H-7']+="; wall joint nick at (1000,895)"
d['new']=[
 {"agent":"decorator","cell":"H-7/b4","box":[1002,912,1046,1006],"ids":["chasm-north","chasm-south"],"severity":"low","category":"correctness",
  "title":"the pits' fill does not meet their outline",
  "text":"The fills chasm-north and chasm-south are drawn about 2 px inside the outlines wall-1 and wall-2 and lie on top of them. Where the hand-drawn line swings outward a pale sliver of paper shows between fill and line, e.g. at (1031,922), (1010,942) and (1036,974); where it swings inward the fill lightens the line, e.g. at (1012,924) and (1033,944). Right: the dark fill reaches the line all round with no pale gap and no lighter patch on the line, as the pools do, whose fill follows the whole outline and lies under it. Also in: H-8."},
 {"agent":"cartographer","cell":"G-9/b4","box":[850,1148,946,1202],"ids":["wall-12","wall-10","wall-14"],"severity":"low","category":"correctness",
  "title":"the south pools stop short of the chamber wall",
  "text":"Pool wall-12 ends 3 to 7 px before the south wall wall-t5ef84, so a pale strip of floor runs behind it that looks like a way round. In the texture and the heights the water fills both bays, down to about (884,1198) and (912,1197), and the walkable floor has only a coral shelf and a scrap there; the game's map draws this pool, the only one it has, right up to the wall. Right: wall-12 reaches the wall in both bays, from about (878,1186) round to (917,1192), and the floor is cut with it. The same, smaller, at wall-10, whose water runs west to about x 853, and wall-14, whose water runs east to about x 941. The decorator's water-pool-12, water-pool-10 and water-pool-14 then follow the new outlines."},
 {"agent":"compose","cell":"K-8/b3","box":[1398,1018,1414,1032],"ids":["wall-t39aa9","wall-t3cccb"],"severity":"low","category":"design",
  "title":"nicks where two wall pieces meet",
  "text":"Two wall pieces that share an end point are each inked with a blunt end, so a wedge-shaped nick shows in the line at the joint. In drawing.svg the ends are the same point, so the drawing is right. Seen at (1406,1026), (1418,903), (1000,895), (756,1053), (782,1022), (745,1106), (857,1174) and (937,1152); the joint at (756,1053) lies inside wall-t0a239, at a sharp bend. Right: the line runs on through the joint in one stroke. Also in: K-7, H-7, F-8, F-9, G-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 173/4

- The two open passages in the north have no exit label: no file here says where they lead. A person who knows could add the names.
- The pits are filled as dark rock, not water, against the brief's water table. The heights (about 7 yalm down) and the game's map agree with the decorator, so no finding.
- The game's map shows only the south pool; the other 22 are drawn from the data. They make the narrow tunnels busier, but the ways stay readable.
- The reach check calls the cave an island only because the brief lists no exits.
- The drops the check lists were compared with the texture from above (corals, plants, shelves), not each in 3D.
- Unsure: whether the strip behind the south pool deserves more than `low`. It is 1 to 2 yalm wide and leads nowhere.
""")

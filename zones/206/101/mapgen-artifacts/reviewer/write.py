import json
p='out/review-delta.json'; d=json.load(open(p))
up="ledge-11 ledge-13 ledge-t9c820 ledge-t43f40 ledge-t6515b ledge-16 ledge-9 ledge-tedf9f ledge-10 ledge-12 ledge-14 ledge-15".split()
lo="ledge-21 ledge-23 ledge-19 ledge-25 ledge-17 ledge-27 ledge-18 ledge-28 ledge-20 ledge-22 ledge-24 ledge-26".split()
cells="F-6 G-6 H-6 I-6 J-6 K-6 F-7 G-7 J-7 K-7 G-8 J-8 F-9 G-9 H-9 I-9 J-9 K-9 F-10 G-10 H-10 I-10 J-10 K-10 H-5 I-5 H-11 I-11".split()
for c in cells:
    d['coverage'][c]=d['coverage'][c].split('; the stairs along')[0]+'; the stairs along the pier are missing'
d['summary']="The plan is right: ring, stands, piers, arena, corridor and chambers stand where the data has them, the lines join, and the way in from Fei'Yin is clear. The stairs along both sides of every pier are missing, and the edges of the middle walk are closed across them. The whole map has one floor colour and no shadow, so nothing shows that the arena lies some 27 yalms below the ring."
m="Measured on heightmap.stands beside all six piers, on both sides and in both tiers: in a strip from about 2 to 14 px off the pier's wall most lines along the climb have no step over 0.7 yalm (a few have one or two, at cracks), while from about 20 px off the rows step by 1 yalm. mg view shows half-high steps there, for example --at 850,1215 --yaw 250 --height 24 --pitch -5. "
d['new']=[
 {"role":"cartographer","cell":"I-6/b1","box":[1112,695,1136,745],"ids":up+lo,"severity":"medium","category":"wrong",
  "title":"The middle walk's edges are closed across the stairs along the piers",
  "text":m+"So each part of the stands has three stairs, not one: the one in its middle and one along each of its two piers. The 24 named lines, the upper and the lower edge of the middle walk (height 14.4), run on to the pier and shut these stairs. Right: end each of them where the stair begins, about 14 px off the pier's wall, with a gap like the ones at the middle stairs; keep the rest of each line. Leave the ring's edge as it is unless you find a way up there: the height map is cut at 20.6 yalm, and in 3D the stairs seem to stop below a face at the ring. Look at that end and say in your handoff what you find. Seen at every pier; also in: F-6, G-6, H-6, K-6, F-7, K-7, F-9, K-9, F-10, G-9, J-9, H-10, I-10."},
 {"role":"decorator","cell":"I-6/b2","box":[1106,655,1136,820],"ids":["seats.upper","seats.lower"],"severity":"medium","category":"missing",
  "title":"The stairs along both sides of each pier are not drawn",
  "text":m+"The map shows only the stair in the middle of each part, and the seat rows run on to the piers. Right: beside each pier, on both sides, stair lines about 12 px wide in the lower and in the upper tier (F-08), drawn like stair.ne.lower and stair.ne.upper, and the rows of seats.lower and seats.upper ending just before them. Leave the middle stairs as they are. The lines of the middle walk are asked open there in a finding for the cartographer. Also in: H-5, I-5, F-6, G-6, H-6, J-6, K-6, F-7, G-7, J-7, K-7, F-9, G-9, H-9, I-9, J-9, K-9, F-10, H-10, I-10, K-10, H-11, I-11."},
 {"role":"compose","cell":"H-8","box":[633,413,1543,1459],"ids":["tone","floor-2"],"severity":"medium","category":"readability",
  "title":"No height tone and no shadow on the stands",
  "text":"Every floor I sampled on the finished map has the same colour, #f1daa4: arena (height 1.6), middle walk (14.4), ring (28.5) and the north chamber. H-02 asks for a flat shade by height, and by mg tone's own step of 15 yalm the ring is more than one shade above the main floor. shading.gen.tone has only tone.L0.b0, which covers floor-1; shading.gen.drops is empty, so no ledge has its shadow (H-06). mg tone knows heights from -0.98 to 4.37 only. The likely cause: compose takes the heights from the walkable floor, which leaves the stands out, so floor-2 gets neither tone nor shadow. The cartographer's handoff puts it down to the least scale of 120 yalm; that alone would still leave the ring a shade lighter. Right: floor-2 shaded by heightmap.stands or by the heights of its lines, and a shadow at the foot of the parapet and the ledges."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 206/101, Qu'Bia Arena

## Routes

- Fei'Yin to the ring: E-11, F-11, G-11. Open, the arrow and the name are clear.
- Ring eastward, all the way round to the west side: G-11, H-11, J-11, K-10, L-8, K-6, J-5, H-5, G-5, F-6, E-8, F-10. The narrow passages through the piers are open; the south one looked at in 3D is a doorway. It ends at the short line in F-11, along the unseen wall of the data.
- Ring to the middle walk and down to the lowest seats, by the middle stairs: open in five parts of the stands. In the south-west part the stair ends at the ring's closed edge (unseen wall).
- The stairs along the piers: missing on the map, and the middle walk's edges shut them. Raised for the cartographer and the decorator.
- Lowest seats to the arena: no way, the parapet is closed all round. The data has none either.
- Arena by the north gate to the three chambers: H-7, H-6, H-5, G-5, J-5, H-4. Open, dashed under the stands. The five other gates are shut.
- The five blind corridors: J-4, L-8, J-11, E-8, G-4. Each is closed at its end.

## Loose ends of lint

1075,875 and 1101,875 are the two sides of the north gate, where the dashed walls begin. Fine.

## What I am unsure of

- Where the stairs along the piers end at the top. The height map is cut at 20.6 yalm, and in 3D they seem to stop below a face at the ring.
- The unseen wall in the south-west is known only from the simulated walker. Whether people can really walk the ring and the stands beyond it, somebody would have to try in the game. If they cannot, the stands are a part nobody reaches and need paler lines (F-03).
- If they can, the south-west seats may be reached only by a drop from the ring in F-10, which would need a red arrow (E-09). I did not raise it, as nothing shows that people get there.
- The way from the entrance to the arena: probably a transport. Nothing on the map tells a player how to get there, and the style guide asks for nothing here.
- The title says "Map #2 - Arena". That comes from the zone's data; I could not check the number.
- The seat rows are four lines to a tier where the game has about ten and thirteen. I accept the decorator's reason.
""")

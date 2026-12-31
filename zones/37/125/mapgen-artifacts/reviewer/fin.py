import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and can be walked: every hall, ramp, doorway and ledge agrees with the height map, and nothing closes a way. No label is right, as neither the data nor a game map names anything. Three points are left: the levels hardly differ in tone, open ledge ends are finished in two ways, and one marker lies off the floor."
d['new']=[
{"role":"cartographer","cell":"G-9/d3","box":[842,1107,1206,1261],"ids":["floor-21","floor-22","floor-23","floor-24","floor-25","floor-26"],"severity":"low","category":"readability","title":"The levels of the halls have almost the same tone",
"text":"In the two square halls floor at 0, 2.5 and 6 yalm lies side by side and has practically one colour, so only the soft shadows tell which side of a ledge is high. The great hall and the two balconies (6 yalm) and the north hall (-4 and -5 yalm) also look level with the corridors at 0. The cause: no heights are set, and mg tone then spreads the shades over 120 yalm, 15 yalm a step, while the map's floor lies between about -5 and 6. H-02 wants each area's height to show in its shade. Try the three heights with mg tone, for example lowest -5, main 0, highest 6, or a somewhat wider span if that is too strong, and look at the square halls. No line needs to change. Also in: H-9, I-9, G-10, H-10, I-10, G-8, H-8, I-8, F-8, J-8, H-4."},
{"role":"compose","cell":"F-6/c2","box":[767,748,803,756],"ids":["ledge-32","ledge-33","ledge-34","ledge-35","ledge-36","ledge-37","ledge-38","ledge-39"],"severity":"low","category":"design","title":"Open ends of ledges beside ramps are finished in two ways",
"text":"The eight short ledges of the corner halls (ledge-32 to ledge-39) narrow at their open end, while the ledges of the north hall and the square halls, such as ledge-1, ledge-60 and ledge-61, are cut off square. All of them end in the same way, where a ramp comes level with the floor. W-10 has rules for both, a point in the open and full width at an opening, but the same case should look the same on one map. The drawing has plain lines in all places, so no role can change it. Also in: E-7, J-6, K-7, E-9, K-9, F-10, J-10."},
{"role":"data","cell":"I-14/b4","box":[1100,1830,1144,1870],"ids":["map_to_a"],"severity":"medium","category":"correctness","title":"Marker map_to_a lies on empty paper, 210 px south of the last floor",
"text":"The brief lists the marker map_to_a at (1122,1850) among the points the drawn floor must hold. The southernmost floor of the map ends at about y 1638, and the data has no floor near the marker. It was set by hand. The arrival point in the list of exits, also set by hand, is at (1122,1591), in the middle of the east portal's ring. An editor should say where the marker belongs; the ring is the likely place, but nothing here proves it. The drawing is right to have no floor there."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0, map 37/125 (Temenos)

All 55 cells were looked at. There are three findings: one low for the cartographer (tone of the levels), one low for compose (ledge ends), one medium for the data (marker map_to_a).

## Routes

- East portal to the south corridor: I-13, I-12, I-11. Open; the walkway between the rails reads as the way out of the ring.
- West portal to the south corridor: G-13, G-12, G-11. Open through door _11p.
- South corridor, west to east: G-11, H-11, I-11. Open through one doorway; both outer ends are doors that never open and are drawn as walls.
- South corridor to the square halls: G-11 to G-9 and I-11 to I-9. Up a ramp and through a doorway; open.
- West square hall to the east one: G-9, H-9, I-9. Open on the low floor. The ramps to the platform and the galleries are open, but the levels are hard to tell apart (finding).
- Square halls to the great hall: G-9 to G-8 and I-9 to I-8. Open from the north galleries.
- Great hall to the balconies: G-8 to F-8 and I-8 to J-8. Open through the room between the two stepped rooms; the balconies end at their edge, with no way down.
- Great hall to the north crossings: G-8 to G-6 and I-8 to I-6. Down a ramp; open.
- North crossings to the north hall: G-6 to H-4 and I-6 to H-4. Down a ramp; the low middle floor is open at its four corners.
- West side: G-6, F-6, F-7, E-8, F-9, G-9. Open; two ramps lead down in each corner hall.
- East side: I-6, J-6, J-7, K-8, J-9, I-9. Open, the mirror of the west side.

## Cleared up

- The ledge round the middle of the north hall (H-4): the height map has a step of 1.0 yalm there, so the line is right by W-05, although the floor data runs across it and stops.geojson has nothing there.
- Door _j1e is a point in the middle of the west ring, no doorway.
- The gaps lint names at y 1472 are the jambs of the two doors; the finished map joins them.
- The free ends lint names are the ends of ledges at ramps, as in the height map.
- The pillars decor-check names stand on the ledges in the 3D view too.

## Unsure

- There is no game map, so I could compare only with the data. Whether the game shows the low step in the north hall or the pillars, I cannot tell.
- The brown of the portal shafts rests on the dark backdrop in the texture. An editor who knows the place should confirm that nobody walks there.
- The right place for the marker map_to_a is a guess.
- Whether people can leave by the west portal: the data has no exit there, only the door _j1e.
''')

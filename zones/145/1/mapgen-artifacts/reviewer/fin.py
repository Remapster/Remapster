import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"H-13":"way between the south camps open, palm clear of the wall","I-13":"small camp's corner and south camp wall clean","H-14":"closed block and palms clear, camp wall unbroken","I-14":"east wall of the south camp clean"})
d['summary']="Both changes of the ticket are in the map as asked: the central hollow is a green pond with its line as the edge, and each tunnel has its short ledge with the way beside it open. All ways, exits and labels are clear. One thing sends it back: the four sunken channels that the floor data has as water, the one under the stone bridge above all, are still plain floor."
d['remarks']={"cartographer:tunnel-hollow-ledges":"followed","cartographer:hollows-with-water":"followed"}
d['new']=[{"role":"cartographer","cell":"G-10/a2","box":[838,1246,861,1313],
"ids":["floor-4","wall-13","wall-15","wall-16","wall-18"],"severity":"medium","category":"missing",
"title":"The sunken channels with water are drawn as plain floor",
"text":"The channel under the stone bridge is a sunken bed with water in the floor data: the brief lists 283 square yalms of it, from (840,1254) to (858,1306), and in its table of hollows deep water at (849,1261), (849,1291) and (850,1303), about 3 yalms and more under the floor beside it. W-12 says that such a hollow is water, also where the 3D view and the game map show bare ground, and its check asks that each hollow of that table is a pond. The map has only two faint lines with the floor colour between them, while the central pond a few px east is green. Right would be: no floor between wall-13 and wall-16 north of the bridge and between wall-15 and wall-18 south of it, with a handoff that the decorator fills both parts with rm-f-pond; the bridge stays floor on top. Three channels of the same kind in the north camps have no line and no water at all: about (800,544) to (828,605), (800,803) to (826,864) and (992,800) to (1018,861). The table has deep water in them at (817,540), (811,611), (822,588), (820,809), (813,799) and (1006,864), and the walkable floor has a gap along each. They want the same water, with a shore along both sides. Whether people can wade through is not proved. But stops.geojson, which has unseen walls round the three ponds, has none along the banks of these channels, and strips of reached floor lie on both sides. So keep the shores light, as S-04 has it for water people walk into (data-landing), not as heavy walls, so that no way looks shut; leave the question about wading in the handoff for the editor. The puddles of 20 to 40 square yalms in the camps are not meant. Also in: F-4, F-5, F-6, F-7, H-6, H-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 145/1 (Giddeus)

All 50 cells were looked at. The ticket's two changes are both in the map:

- **tunnel-hollow-ledges**: the two short ledges lie on the sharp step of the height map (3.1 to 0.8 yalm at (1101,922), 3.1 to 0.9 yalm at (974,998)). Both ends are free, and the ways beside them are open.
- **hollows-with-water**: the hollow at (930,1313) is a green pond up to its line. No brown is left, and the rock beside it is bare.

One new finding, medium, for the cartographer: the four sunken channels with water are drawn as plain floor, the one under the stone bridge (G-10) and three in the north camps (F-5, F-6, H-6). W-12 and the brief's table of hollows ask for water there.

## Routes

- West Sarutabaruta to the north-west camp and on south: G-3, G-4, F-5, G-5, G-6, G-7. Open all the way; the channels in the camps raised.
- West Sarutabaruta to the north-east camp and on south: G-3, H-4, H-5, I-5, I-6, H-6, H-7, I-7. Open; ledge-5 leaves the way beside it free.
- North-west tunnel to the west passage, the two round chambers and the middle camp: G-7, G-8, F-8, H-8, H-7, G-9. Open; ledge-6 leaves the way beside it free, and the holes read as holes.
- North-east tunnel to the east passage and the east camp: I-7, I-8, J-8, I-9, J-10. Open.
- Middle passage to the high side of the middle camp and on to the east camp and the south camps: H-8, H-9, H-10, I-10, I-11, I-12, H-13, H-14. Open; the way through the east gate hut reads as open. From the high side the red arrows show the drops.
- Middle camp over or beside the bridge to the west camp and the west pond: G-10, F-10, F-11, E-11, E-12. Open; the dead end is explained by its pond.
- Middle camp to Balga's Dais: G-10, H-11, G-11, G-12, F-12. Open; the way through the west gate hut reads as open.
- East camp to the far east camp and its pond: J-10, K-10, K-11, K-12, and back by J-12. Open.

## The tools

- lint: four loose ends, all at ledge-5 and ledge-6. They are free on purpose, as the remark asks.
- reach: only the six huts and blocks that are closed on purpose.
- doors, labels, leaders, decor-check: nothing.
- drops: 27 places, the tallest 1.9 yalm. I looked at the list, not at each spot in 3D. The cartographer's handoff single-wall explains the shelves at the foot of the walls.

## What I am unsure of, for the editors

- **Can people wade through the four channels?** The walkable floor has a gap there. The simulated walker finds no unseen wall along them, unlike at the three ponds. Nobody has tried it in the game as far as the files say. The finding asks for water with light shores, which fits if they can. If they cannot, the shores must be walls, and the west strip in F-5 is then cut off from its camp.
- **The game map shows no water in the channels.** I went by W-12, where the data decides at the bottom of a hollow. The one remark on this map names only the hollow at (930,1313).
- **The two one-way drops**: I did not measure their lowest places again, near (988,1272) and (1257,1496).
- **The three holes** in the round chambers: that people fall through them to 145/15 is from the handoff and the markers; I did not check it in 3D.
""")

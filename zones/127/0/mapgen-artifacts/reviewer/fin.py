import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads well: the way from the Qufim Island exit through both halls to the plateau is open on both branches, and the name and arrow stand where the game map has them. All four walls of crystal now end in points as the three remarks ask, with no gap to the walls beside them. Two blemishes are left: the fill of the boulders and one large trunk that is not drawn."
d['remarks']={"decorator:west-hall-crystal-ends":"followed: points at 954,968 and 1150,1108, no line across the ends, the wall ends at 970,998 and 1121,1106 are covered",
"decorator:east-hall-crystal-ends":"followed: points at 1222,1133 and 1396,1135, no upright lines, the wall ends at 1254,1144 and 1369,1145 are covered",
"decorator:north-crystal-ends":"followed: all four points are at the places given, half opacity and paper colour kept, no gap to wall-5 to wall-9; the points of crystal-north-east are short and blunt, because the cliff lines end only a few px from them"}
d['new']=[
{"role":"decorator","cell":"H-8/c4","box":[994,1028,1300,1206],"ids":["rock-1","rock-2","rock-3","rock-4"],"severity":"low","category":"design","title":"The four boulders in the halls are filled with grey-brown instead of bare paper","text":"rock-1 to rock-4 lay the rock colour inside the outlines of the boulders. F-05 (2026-12-29) asks for a full outline and bare paper inside for a rock beside the walked floor that nobody can get onto. The boulders are about 2 yalms high and 8 wide. At rock-1 the fill also misses the outline on its south-west side, at 1040,1078, and leaves a light sliver. Right: only the outlines ledge-t2fda2, ledge-t6ecab, ledge-1 and ledge-t0d5c0 with the paper showing inside, so these four fills go; the outlines stay. Also in: H-8/b3, J-9/b4, J-9/c3."},
{"role":"cartographer","cell":"F-7/a4","box":[722,939,731,948],"ids":["floor-2","wall-4"],"severity":"low","category":"missing","title":"A thick trunk at the mouth of the north way is not drawn","text":"At 726,944 the floor data has a hole of 12.7 square yalms, 723,940 to 730,947: a trunk as thick as a pillar that people walk round, just north of wall-4. The 3D view from 690,985 to the north-east shows it standing free on the snow. The map has plain floor there. W-08 leaves out only holes under 9 square yalms. Right: a small closed natural outline round it with no floor inside, and floor left free between it and wall-4. The other trunks and boulders on the plateau are under 9 square yalms, and the fallen logs are small free-standing things: both stay out."}]
c=d['coverage']
c['F-7']+="; a trunk at 726,944 is missing (raised)"
c['H-8']=c['H-8'].replace('are walked round','are filled with rock colour (raised)')
c['J-9']=c['J-9'].replace('are boulders people walk round','are filled with rock colour (raised)')
c['E-8']+="; the unseen walls and barriers here are a fallen log (left out, W-08) and rough ground at the wall"
c['E-7']+="; the unseen walls here are fallen logs, left out by W-08"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 127/0 (Behemoth's Dominion)

Two findings, both low: the grey-brown fill of the four boulders in the halls (F-05), and a thick trunk at 726,944 that is not drawn (W-08). All 27 cells were looked at. The three new remarks on the ends of the walls of crystal are followed.

## Routes

- Qufim Island exit to the east hall, by M-9, L-9, K-9, K-10, J-10: open, name and arrow clear. The crystal closes the hall to the north.
- East hall to the west hall, by J-9, I-9, H-9: open. The crystal reads as a barrier, and the pale walls behind it as ground out of reach.
- West hall to the plateau by the north way, H-8, G-8, G-7, F-7: open; the covered part has open mouths. Raised: the trunk at its west mouth.
- West hall to the plateau by the south way, H-9, G-9, G-8, F-8, E-8: open; the covered part has open mouths.

## What the checks flag, and why it is fine

- lint, 12 loose ends: ten lie under or at the edge of the two hall crystals, which close them. The other two, wall-5 and wall-11, taper out where the game map's edge of the high ground ends.
- reach, 3 islands: the tops of boulders in the halls.
- drops, 3: at 602,883 and 590,878 rocks at the foot of the plateau's north wall; at 904,1169 a step of 1.5 yalms at the wall. Judged from the pictures, not in 3D.
- decor-check, 4: rock fills under their own ledges, and crystal-north-west over the ends of wall-6, as its handoff says.
- stops, 5 unseen walls on the plateau: they lie at or near the logs the texture map shows. I saw one log in 3D, not each.
- gone.md, 1 spot: the old square end of crystal-north-west, taken away by the remark.

## Unsure

- In 3D the walls of crystal are rows of smooth white humps, like the crystal chain of L-06. The game map draws them as wide bands in one piece, and the remarks ask for bands, so I raised nothing.
- F-05 names a "large rock". Whether boulders of 8 yalms count is for the editors.
- The arrow starts about 30 px after the drawn way ends. The game map has a similar space, so I raised nothing.
""")

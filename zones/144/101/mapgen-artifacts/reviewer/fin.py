import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: a chamber with a fence, a tunnel, a walkway with pillars and the round platform before the statue, all closed as an arena should be. Shapes and places match the texture and height maps. Only blemishes are left, most of them where spikes in the ring nobody reaches meet."
def f(cell,box,ids,cat,title,text): return dict(role='cartographer',cell=cell,box=box,ids=ids,severity='low',category=cat,title=title,text=text)
d['new']=[
f('L-6/c2',[1548,755,1564,772],['wall-61','wall-74','wall-79','wall-80'],'correctness','Short seams double an outline or poke past it',
 "wall-61 cuts a sliver off the corner of wall-23 and shows as a second line 3 px beside it. wall-74 does the same at the corner of wall-22 (1587 to 1595, 1217 to 1225), and wall-79 runs along the outline of wall-28 from 1517,1269 to 1512,1294. wall-80 pokes about 3 px out past the outline at 1465,1242 (W-04). None of the four corners needs a second line: take out wall-61, wall-74 and wall-79 where the outline already runs, and end wall-80 on the outline. Also in: K-10, L-9, L-10."),
f('J-10/c1',[1250,1218,1294,1276],['wall-32','wall-3','wall-33','floor-1','floor-2'],'correctness','Spike and star pillar drawn as one rock',
 "The round spike round 1264,1254 and the star pillar round 1308,1278 are one shape on the map. In the texture they stand apart: ground about 5 to 10 px wide lies between them, from the ring ground at 1287,1246 down to the ground of floor-2. Right would be the spike with its own east side, or at least a seam between the two as the other clusters have. At the same spike wall-33 shows as a pale smear on the platform's floor, from 1258,1220 to 1276,1226, inside the rim wall-112; end it on the rim."),
f('G-7/c4',[874,930,902,960],['wall-107','wall-4','wall-5','floor-106'],'correctness','Reached floor north of the tunnel mouth drawn as rock',
 "The reached floor runs up between the cave wall and the first rock to about 899,933, about 2 yalm wide at its foot. The map closes it off at y 952 with a square step and shows rock there. Let the floor run up beside the rock and close it at the narrow slot near 899,934, where the data ends the way. Whether people fit through the slot stays open, so keep it shut. Also in: G-8."),
f('C-8/d2',[403,891,642,1108],['wall-107'],'design','Cave wall behind the fence as strong as the fence',
 "The strip between the fence wall-109 and the cave wall is out of reach, yet its outer wall has full strength, so the two dark lines read as a walk round the chamber. The ring round the platform is paler for the same reason (F-03). Split wall-107 where the fence meets it, at about 619,930 and 640,1046, and give only the piece behind the fence data-unreached; the tunnel's walls and the fence stay as they are. Also in: C-7, D-7, E-7, D-9, E-8, E-9."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 144/101, Waughroon Shrine

The map is sound. Four low findings, all for the cartographer.

## Routes

The map has no exit, no passage and no named place, so the walk starts in the west chamber.

- West chamber to the tunnel: D-8, E-8, F-8, G-8. The way is open and wide. The space between fence and cave wall looks like a second walk; raised (low).
- Tunnel to the walkway: G-8, H-8. Clear; rocks close both sides. The pocket of floor north of the mouth is drawn as rock; raised (low).
- Walkway to the platform: H-8, I-8, J-8. Open between the last pair of pillars, no line across.
- Platform to the statue: K-8, L-8, M-8. The way ends at the statue's foot, which shows why.
- Platform's rim all round: I-7, J-6, K-6, L-7, L-9, K-10, J-10, I-9. Closed; no red arrow, as the data has no drop people can take.
- Ring round the platform: paler as a part nobody reaches, closed on the outside, with no opening that promises a way.

## Checks

- lint: its 17 stubs are short seams between spikes. Four seams are raised, the others are right.
- drops: the three beside walked floor are 0.8 yalm at most and need no line. Those elsewhere stand inside the solid spikes.
- decor-check: the pillars stand on the parapets in the game too.
- reach: the closed parts are meant, and the reasons hold.

## Unsure

- The slot of about 0.4 yalm north of the tunnel mouth (899,934): the data gives no way through, but no wall was found there. If people fit through, the ring is reached and its lines need full strength. Only a try in the game settles it.
- There is no game map, so landmarks were compared with the texture and height maps only.
- Whether the strip behind the fence is large enough to count as a part nobody reaches (F-03).
""")

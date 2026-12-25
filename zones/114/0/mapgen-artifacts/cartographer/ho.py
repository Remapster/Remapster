import json
D,R='decorator','reviewer'
def e(id,to,text,box=None,meant=False):
    o={'id':id,'for':to,'text':text}
    if box:o['applies_to']={'box':box}
    if meant:o['meant']=True
    return o
H=[
e('map-ends-at-cliffs',[D,R],'The data has walkable ground outside the ring of cliffs. It is left out on purpose: the game map ends at the cliffs (F-04). Hills outside are free for stencils. The short wall ends outside the ring are cliffs that run on, as the game map draws them.'),
e('tunnels-under-desert',[D,R],'The seven dashed ways are covered ways the game map does not draw. North, middle, Cloister and south end under the open desert, so they are floor-L0 with dashed sides to their end, not context: compose drew no sides for context lying on other floor. Their paper-coloured ends are cut off straight, without a fade.'),
e('tunnels-moved',[R],'Moved on purpose so that dashes do not run on top of a cliff line: the north tunnel up to 10 px west past its exit and some px east at its mouth, the long part of the north-east tunnel 7 px north, the west tunnel up to 7 px west near y 1150. North, middle, Cloister and south tunnels are also drawn shorter past the exit than the data has them.'),
e('mouths-widened',[R],'At the three natural mouths (west 694 1162, north 1141 809, east 1335 1045) the rocks stand up to about 5 px further apart than in the data, so that the way in stays open at this scale. The gates of the sunken courts are 8 px wide for the same reason; in the data they are about 3 px.'),
e('north-east-exit-meant',[R],'Exit z366 is reached through the covered way from the court gate at 1360 907, under the cliff line. The reach check takes the cliff above the way for a wall across it.',[1270,840,1370,910],True),
e('west-end-meant',[R],'The west tunnel past its exit, under the cliff line.',[648,1085,692,1112],True),
e('stairs-in-courts',[D],'Steps show in the texture map in the four sunken courts: near 925 816, 912 829, 912 835, 899 849; 1341 912, 1328 925; 1008 1052, 988 1072; 944 1219, 957 1232. The floor there is left plain.'),
e('oasis',[D],'The Oasis of Garidav: two ponds, box 786 1159 823 1211, traced as wall-t84e51 and wall-tcb8e9, with palms round them. No shore line is drawn: pond edges are the decorator\'s (S-04).',[770,1140,835,1215]),
e('outpost-tent',[D],'The outpost is a round red tent at 744 1230. Nothing is drawn for it.',[734,1220,756,1240]),
e('boulders',[D],'Large round rocks stand at 925 1312 and 848 750, small ones near 1140 720. They have no wall line; a landmark or stencil may show them.'),
e('court-debris',[D],'Fallen stones lie at the east end of the middle court, box 1040 1064 1052 1080. The arm rises there to the desert and is drawn open, as on the game map.',[1036,1062,1054,1082]),
e('dune-arches',[D,R],'The two pale arches mark the two high dunes (H-03), about 20 yalms over the ground. The southern one starts late so that it does not cross the Cloister tunnel.')]
for i,b in enumerate([[966,811,986,824],[1003,870,1016,889],[903,968,922,981],[1195,967,1207,987],[744,1030,758,1049]],1):
    H.append(e(f'sand-pit-{i}',[D,R],'A steep pit in the sand, 6 to 8 yalms deep, closed on purpose: people can only drop in. The game map does not show it.',b,True))
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Eastern Altepa Desert, 114/0, round r0

There were no remarks and no findings.

## Drawn
- One floor of natural ground inside the ring of cliffs, as the game map has it, with the wall line along the cliffs in the data. The traced lines had many gaps there, so the ring is redrawn by eye from the texture map, the height map and the traced lines. It has new ids, not the `wall-t` ones.
- The short ends of cliffs outside the ring, as on the game map.
- Four built, sunken courts, open where they rise to the desert.
- The seven tunnels to the exits as covered ways. The game map does not show them.
- Five steep sand pits as ledges, and an arch for each of the two high dunes.

## Moved or left out on purpose
- Ground outside the cliffs is left out, though the data counts it as walkable.
- Three tunnels are shifted by up to about 10 px, so that their dashes do not lie on a cliff line. The three natural mouths and the court gates are wider than in the data.
- Traced lines at the ends of terrain pieces (north-west and east), the closed stub south of the middle court, the ponds, the tent and the boulders are not drawn. The last three are for the decorator.

## Checks
- `svgq reach` reports exit z366 as cut off, because the cliff line crosses its tunnel. The tunnel runs under the cliff. The entry is marked as meant.
- `svgq lint` lists loose ends: the cliffs that run on outside, and the open ends of the courts.
- `measure drops` still lists many drops. I looked at the tallest ones only: they are palms at the oasis, ground outside the ring and rock over the tunnel mouths.

## Unsure
- Whether players can get to the ground outside the cliffs.
- Whether the four tunnels that lie under the open desert read well across the floor, and whether their straight ends without a fade are acceptable.
- Whether the five pits should show: the game map leaves them out.
- The floor in the courts is drawn as natural ground because sand covers it; it could also be laid floor.
''')

import json,re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="wall-t580fe"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
h=json.load(open('out/handoff.json')); H={e['id']:e for e in h}
DR=["decorator","reviewer"]
i=h.index(H['south-field-open'])
h[i]={"id":"south-closed","for":DR,"applies_to":{"box":[736,1424,1380,1660]},"text":"The ground south of the hills is left out by the remark south-ground, though the data has walked floor there. One cliff line, wall-t7fb5b, closes the zone from G-11 to J-12 as on the game map. It runs along the north foot of the low hills and straight over the saddles between them, where the data has no rock. Nothing is drawn south of it: no hills, field walls or arches."}
h.insert(i+1,{"id":"south-strip","for":DR,"meant":True,"applies_to":{"box":[1036,1420,1276,1532]},"text":"The strip between the long field wall and the south cliff is closed on all sides, as on the game map. In the data players come in over the saddles in the south, which are left out by south-ground. So it is walked floor, not a part nobody reaches: its lines keep full strength."})
H['la-theine-exit'].update(text="The way south to La Theine Plateau (z2sc) runs between two cliffs. Its zone line is at y 1483; the floor goes on past it to y 1540, about as far as the game map draws it, and fades out. The land west of the west cliff, x 736 to 752, is left out too: it is reached only past the exit. The arrow belongs below the end of the way.",applies_to={"box":[780,1470,826,1580]})
H['field-wall-unsure'].update(text="The west end of the long field wall, x 1040 to 1083 with its short arm down to the cliff, stands in the pictures and on the game map, but the walkable floor runs through it. It is drawn as a wall. The field wall at (1201, 1424) to (1232, 1455) is left out by south-ground; the game map has none there.",applies_to={"box":[1036,1420,1235,1462]})
H['markers-off-floor']['text']="The hand-placed markers at (601, 508), (639, 976), (1192, 749) and (796, 1577) lie past the end of the drawn floor or at its very end; the ways there are not drawn that far."
H['markers-off-floor']['applies_to']['box']=[600,470,1200,1600]
t=H['hill-gaps']; t['text']=t['text'].split(' At the end of the data')[0]+" This is for the hills inside the field only: the southern row is a closed cliff (south-closed)."
t['applies_to']['box']=[842,746,1140,1340]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"Both strokes are gone. By the remark south-ground the whole southern row of hills is left out, so wall-4 and wall-16, which the finding wanted to keep, went with their hills. One unbroken cliff line, wall-t7fb5b, runs there now.","changed":["wall-17","wall-t1087f","wall-4","wall-16","wall-t7fb5b"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# West Ronfaure, 100/0, round r0

This round takes the ground in the south out, as the editors decided, and answers one finding. The rest of the drawing is as before.

## The remarks
- south-ground: the ground south of the hills is gone, with its hills, field walls and arches. One cliff line closes the zone from G-11 to J-12, as on the game map. It follows the north foot of the low hills and goes straight over the saddles between them.
- south-ground-1 to south-ground-4: nothing is drawn in the four boxes.
- The way to La Theine Plateau at F-12 stays, with a cliff on each side. Past the zone line at y 1483 its floor goes on to y 1540 and fades.

## The finding
- F008: both loose strokes are gone, and so are wall-4 and wall-16 beside them, as their hills are left out.

## Left out besides
- The land west of the way to La Theine Plateau, x 736 to 752. It was reached only past the exit, and the game map has none.
- The field wall at (1201, 1424) to (1232, 1455). It stands south of the long field wall, and the game map has none there.

## Different from the game map, on purpose
- The rows of low hills inside the field are not closed ridges: people can walk over the saddles.
- The hall in the wall arm is open to Northern San d'Oria only.
- The land east of the two exits to East Ronfaure is left out, except the short ways.
- The larger ruined field walls north of the long one are drawn. Those under about 24 px in all are left out.

## Unsure
- The strip between the long field wall and the new cliff has no way in on the map. In the data players come in over the saddles in the south, now left out, or through the west end of the field wall, x 1040 to 1083. The wall stands there in the pictures, but the walkable floor runs through it. It is closed, as on the game map. If players can pass there in the game, the wall should be open.
- Whether the ruined walls the game map leaves out are too many.

## Checks
- reach: every exit is reached except z2sa. That one, the Outpost and the strip in the south are listed as meant.
- lint names free wall ends: ruined walls, tower doors, the cut ends of the city wall and lines on steep necks. They are meant.
- drops still lists many places with no line. I looked again only at the south this round.
''')

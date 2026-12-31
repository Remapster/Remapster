import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the arena, its closed rim, the north shelf and the south tunnel in their true shape. Both drops have their ledge where the height map has the step. Two low points are left, both for the editors: patchy tone on the north shelf, and a subtitle that names an entrance the map does not show."
d['coverage']['H-12']="tunnel out of reach from the arena, pale lines on the rock, flat floor at height 4, clean"
d['coverage']['H-13']="tunnel closed at v 1640 where the ground ends; no exit in the data (E-01), clean"
d['new']=[
{"role":"compose","cell":"H-7/b3","box":[966,904,1062,930],"ids":["floor-3","ledge-te9abb"],"severity":"low","category":"design","title":"Two light patches on the flat north shelf",
"text":"At the south corners of the shelf, round (982, 914) and (1048, 918), the floor is lighter than between them. The height map is flat there: -4.0 to -3.8 yalm along v 916 from u 962 to 1068. So neither patch is a height. The shadow at the foot of ledge-te9abb is strong in the middle and nearly gone toward both corners, though the drop is about 4 yalms along the whole ledge. Right would be one even shadow along the whole foot (H-06), with no lighter patch in the corners."},
{"role":"data","cell":"H-7/b4","box":[966,920,1064,944],"ids":[],"severity":"low","category":"wrong","title":"Check the subtitle 'Map #3 - North Entrance'",
"text":"The subtitle under the title names a north entrance, but this map shows none: the data has no exit or passage, the north end is a 4 yalm drop behind an unseen wall at v 939, and beyond it is open sky. A player may look for a way in at the north. The sandbox has nothing that says where the name comes from, so this is a question: is it the right name for this map in zone.json? If it names the entrance outside from which people get to this battlefield, it can stay."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 31/102 (Monarch Linn)

Nothing sends the map back. Two low findings, both for the editors: the tone on the north shelf (`compose`) and the subtitle (`data`).

## Routes

The map has no exit, passage or named place, so the walk starts on its largest floor, the arena.

- Arena to the north end (H-9, H-8, H-7): the way through the neck is open and ends at a ledge. The pale shelf behind it reads as out of reach. The data agrees: a drop of about 4 yalms and an unseen wall at v 939 that stops people before it, so no red arrow. Raised: the light patches on the shelf, and the subtitle that names a north entrance.
- Arena to the south end (H-9, H-10, H-11): the tunnel is open and ends at a ledge. Cleared up: the height map has a step from 0.3 up to 3.9 yalms at v 1441, and the 3D view shows a rock face from wall to wall.
- South tunnel (H-11, H-12, H-13): pale lines, closed at v 1640. The data has no exit there, and the ground ends in the dark.
- Round the rim (G-8, G-9, G-10, H-10, I-9, I-8): closed all round, on the foot of the rock. The strip east of u 1104 lies behind the wall.

There is no game map to lay beside it.

## Large ground out of reach

- The mountain top, about 32 yalms over the arena, is left out. That is right: it lies over the arena, and nobody gets there.
- The north shelf and the south tunnel are drawn with pale lines (F-03).
- The floating islands are left out (T-06). They can be seen from the arena in the 3D view, so an editor may want them as scenery.

## The checks

lint, doors, labels, leaders and decor-check are clean. reach lists three places, all meant, and I agree with the reasons. drops lists six, the tallest 1.1 yalm: they lie in the clefts, on the slope into the sky and on an island, none of it drawn floor.

## Unsure

- Whether players start or arrive in the south tunnel. If they do, its lines need full strength and the step at v 1440 a red arrow pointing north (E-09). The data does not say; the cartographer's handoff south-step-arrow asks the editors.
- Where the subtitle "Map #3 - North Entrance" comes from.
""")

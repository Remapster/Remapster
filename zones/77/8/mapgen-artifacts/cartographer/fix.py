s=open('scratch/draw.py').read()
s=s.replace("'M712,813 V778 H942","'M677,1009 H692 V994 H712 V778 H942").replace("'M712,1235 V1270 H942","'M677,1039 H692 V1054 H712 V1270 H942")
s=s.replace(""",4.4),
 W('ledge-t6d8b8','M712,813 V994',4.4), W('ledge-t019d5','M712,1054 V1235',4.4)])""",",4.4)])")
s=s.replace(""" W('wall-dais-n','M712,994 H692 V1009 H677'), W('wall-dais-s','M712,1054 H692 V1039 H677'),\n""","")
open('scratch/draw.py','w').write(s)
import json
A=['decorator','reviewer']
h=[
 dict(id='lower-hall-pale',**{'for':['editor']+A},text='The floor west of the straight edge lies 4.5 yalms below the great hall. The data has an unseen wall along that edge and round the deck, on both sides, and no stairs were seen, so it is drawn as a part nobody reaches: pale walls, floor kept, no one-way arrow. The edge itself has its full line. If people can get down there in the game, its three walls need full strength. Please say if so.',applies_to={'box':[460,760,716,1290]},meant=True),
 dict(id='piers',**{'for':A},text='The west side is a row of piers with open arches, and a terrace is seen behind them. The floor data ends at the piers, so one smooth arc closes the floor there; the terrace and its rim are left out on purpose. The piers and the thin posts between them are not drawn.',applies_to={'box':[455,760,600,1290]}),
 dict(id='dais-ring',**{'for':A},text='The ring of the dais (6 yalms) is bare paper with a full outline: it is raised, 1 yalm above the deck, and an unseen wall keeps people off it. The cross-shaped traced lines on it come from the hollow below and are left out. The four bulges are the feet of its columns. The low step round its foot, half a yalm, has no line.',applies_to={'box':[540,942,704,1106]}),
 dict(id='dais-pit',**{'for':['editor']+A},text='The bowl of dark machinery inside the ring goes down to -6 yalms, nobody walks there and an unseen wall closes the deck, so it is a pit. The deck over it is floor. The tall upright piece that stands in the middle, at about (622, 1024), is not drawn: a landmark could show it.',applies_to={'box':[565,967,679,1081]}),
 dict(id='pools',**{'for':A},text='The five blue discs lie on platforms up to 1 yalm high, with ramps or low steps. They have no outline in the drawing. Centres: (782, 854), (782, 1193), (1208, 768), (1208, 1280), (1464, 1024). Without a landmark these halls look empty. The data has no water there. Each has four posts at its corners.'),
 dict(id='columns',**{'for':['decorator']},text='Free columns are not drawn: two in the lower hall at (696, 928) and (696, 1120), four in the east hall round the pool at (1406, 966), (1522, 966), (1406, 1082), (1522, 1082), and rows along the walls of the great hall and the corridors.'),
 dict(id='corridor-stairs',**{'for':['decorator']},text='Stairs in the middle corridor, ribbed, from 4 yalms in the west down to 0 in the east, about x 1165 to 1245. The drawing has plain floor there.',applies_to={'box':[1160,996,1260,1052]}),
 dict(id='doorways',**{'for':['reviewer']},text='The ways between halls and corridors are 26 px wide, the width of the walls in the geometry. The boxes of the doors _k5v and _k5w are 32 and 35 px wide and reach into the frame, so svgq doors calls _k5w "wall through"; the way is open.',applies_to={'box':[1064,1004,1352,1044]}),
 dict(id='shut-doors',**{'for':['editor','reviewer']},text='The bays in the west walls of the north hall (1088, 768) and the south hall (1088, 1280) are doorways with a shut double door in the 3D view. The data names no door and no exit there, and no floor behind, so they are drawn closed. If one of them opens in the game, it needs an opening. The five other bays in the traced lines, in the north and south walls of these two halls and the east wall of the east hall, lie behind a solid wall with a half column in front, so they are left out.'),
 dict(id='no-exit',**{'for':['reviewer']},text='The data has no exit on this map, so the outer wall is closed all round, and svgq reach calls the halls an island. That is meant.',applies_to={'box':[690,630,1600,1410]},meant=True)]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Nyzul Isle, map 77/8, round r0

There were no remarks and no findings. There is no game map for this map, so shapes and places come from the texture map, the height map and the 3D view.

## Drawn
- The great hall with the wide way east, the middle corridor, three square halls and two bent corridors. All of it is laid floor with built walls.
- The straight edge between the great hall (4 yalms) and the lower hall in the west (-0.5 yalms), as a full line.
- The dais: the deck as floor, the bowl under it as a pit, the ring round it as bare paper with an outline.
- The lower hall with pale walls, as a part nobody reaches.

## Left out or moved on purpose
- The terrace behind the piers. The floor data ends at the piers, and one arc closes the floor.
- Bays and steps in the walls under about 1 yalm. The corridors are plain straight shapes, so their ends are up to 1 yalm wider than in the data.
- Five bays that the data has behind solid walls: north and south in the north and south hall, east in the east hall.
- Half columns at the walls, free columns, the pool platforms (up to 1 yalm) and their posts.
- The cross-shaped lines traced on the ring, which belong to the hollow under it.

## Unsure
- Whether people can get down into the lower hall. The data has an unseen wall along the edge; nobody has tried it in the game as far as the files say.
- Whether the ring should be bare paper or floor. It is 1 yalm above the deck, behind an unseen wall.
- What the shut doors in the west walls of the north and south hall are for. The data names no door there.
''')

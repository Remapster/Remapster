import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['I-10']='mirror of G-10: hall closed but for its two ways, plinths and column alike'
d['coverage']['I-11']='_23k open; the loose ends of wall-82 are the sides of a doorway; corridor joins'
d['summary']="Halls, chambers, corridors, doorways and stairs match the data and the game map, and every way is open. The fault of the regeneration ticket is still there: the curved ends of the two north halls lie 4.9 yalms below the balcony behind an unseen wall, but look like floor people get to. Nothing else is wrong."
d['new']=[{"role":"cartographer","cell":"G-6/c3","box":[833,773,959,836],"ids":["wall-1","wall-56"],"severity":"medium","category":"design",
"title":"The curved ends of the two north halls are out of reach, but their walls have full strength",
"text":"The ground at the windows, x 833 to 959 and y 773 to 836, lies at -8.5 yalms, the balcony edge at -3.6 and the hall at -4.0 (measured along x 896). The 3D view shows only a low kerb at the edge and no stairs. stops.geojson has an unseen wall along this whole edge that stops people both ways, and reachable.geojson leaves the ground out. So the doubt in the handoffs west-terrace and east-terrace is settled as far as the data can: nobody gets down, and no red arrow belongs there. On the map this ground has walls as dark as the hall's, so a player takes it for a part to get to. Right (F-03): the walls round it have half their opacity. Split wall-1 at (843,836) and (949,836), and put data-unreached=\"1\" on the piece between them, by (843,811), (833,801), the arc, (959,801) and (949,811). The rest of wall-1 and the ledge ledge-t88b69 border the hall people walk in and keep full strength; the floor stays, as F-03 says and as the game map draws it. Do the same with wall-56 between (1205,836) and (1099,836), beside ledge-t27a45. Also in: I-6."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 for regeneration ticket #329, Bhaflau Remnants, map 75/2

One new finding (medium, cartographer): the curved ends of the two north halls (G-6, I-6) are out of reach but have walls of full strength. All 25 cells were looked at; the rest is clean.

## The ticket

The map does not have it yet. The ledge and its shadow are drawn, but the ground behind looks like floor people get to. The heights (-8.5 against -3.6), the low kerb in 3D, `reachable.geojson` and the unseen wall in `stops.geojson`, which stops people both ways, all agree. My earlier reviews left this open as not proven; the unseen wall changes that.

## Routes

The map has no exits; people come and go by teleporter. I started at the centre teleporter, where people arrive.

- Centre teleporter to the ring of chambers: H-10, H-9, G-9 / I-9, H-8. Open, stairs clear.
- Ring to the northwest hall: G-9, F-8, F-7, G-7, and on to its teleporter in G-8. Open. The curved end in G-6 looks like a part to get to: raised.
- Ring to the northeast hall: I-9, J-8, J-7, I-7, and on to its teleporter in I-8. The same, raised for I-6.
- Ring to the southwest hall and teleporter: F-9, G-9, G-10, G-11, H-11. Open.
- Ring to the southeast hall and teleporter: J-9, I-9, I-10, I-11, H-11. Open.

## What the checks flag, and why it is fine

- 6 loose ends: the sides of three true doorways (wall-39, wall-27, wall-82).
- 8 doors with "no line": each has its 8 px opening about 3 px beside the middle of the door, as one line stands for a double wall.
- 21 drops with a line just off: window pillars, pillar feet and posts, which get no line (W-05).

## What I am unsure of

- **Floor or no floor in the curved ends.** The ticket objects that they are drawn as floor. F-03 keeps the floor of a part nobody can reach and makes only its walls paler, and the game map draws it as floor, so I asked for that. F-03 also says an editor decides where the data and the game map disagree. If the editors want bare paper there, they must say so.
- **The unseen wall** comes from a simulated walker. Nobody has tried it in the game, as far as this folder says.
- **Other maps of the zone.** Halls of the same shape there (F003 names 75/5) should get the same drawing; I cannot see them.
- **Plinths, column and teleporters** still need a comparison with 75/1 and 75/4 (F001, F002).
''')

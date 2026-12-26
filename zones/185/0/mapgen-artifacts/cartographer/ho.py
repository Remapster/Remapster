import json
R=["decorator","reviewer"]
def e(i,t,b,f=R,**k): return dict(id=i,**({"for":f} if f else {}),text=t,applies_to={"box":b},**k)
H=[
e("no-exits","The map has no exit: all four of the original are gone, so the whole town counts as one island. Place no exit labels, arrows or Residential Area label.",[244,540,1720,1425],meant=True),
e("rooms-gone","The 16 house interiors of the original are gone here: their doors are shut and the data has no floor behind them. Their outlines are removed and the street wall runs on across each door. Leave out room names, leaders and counters that pointed into them; the porch at a door is still there.",[172,650,1725,1130]),
e("westgate-shut","The way out of Westgate is closed with a wall where the walkable floor ends. The tunnel behind it stays, with paler lines, as the game map draws it and nobody can reach it. The first pieces of its sides are at half opacity; the dashed rest is drawn by compose at its usual strength.",[740,1240,820,1306],meant=True),
e("eastgate-shut","The same as westgate-shut, mirrored.",[1484,1240,1564,1306],meant=True),
e("north-gate-shut","The way north out of Victory Square is closed with a wall at y 928; the walkable floor ends at y 934. The way behind it stays with paler lines, as at Westgate.",[1134,860,1170,932],meant=True),
e("residential-shut","The exit to the Residential Area is gone. The wall runs across the opening, where the walkable floor ends within 5 px, and the short strip past it is removed. The game map and the data show a street beyond; nobody reaches it and the original leaves it out too.",[1650,540,1700,590]),
e("guild-stairs","The Tanners' Guild is gone, but the stairwell from the street up to the walkway is still there and walkable. Its back wall is new ground of the event and closes where the guild's door was. The flight goes from the space at (550, 1015) down-left to (512, 1025) and back up to (535, 995).",[500,985,570,1042]),
e("tavern-front","The tavern's room is gone; a wall on its front closes the balcony at the back. The balcony stays.",[1405,690,1490,775]),
e("stable-unchanged","The table lists new ground at (1100, 1388) and (1048, 1344). The first is the dark inside of the stable, behind a shut door: the game map fills that building with gold, so it has no outline (R-06). The second is a small niche at the wall, too small to draw. Both stay as in the original.",[1045,1340,1180,1475]),
e("walkways-cut-off","Not sure: the walkways at these houses had no stairs of their own that I could find, only the doors of rooms that are now gone: (667, 1041), (499, 847), (757, 781), (1434, 866) and the tavern balcony (1424, 708). Players may not reach them any more. The brief does not list them as unreached, so their lines keep full strength (F-03 not applied).",[499,708,1484,1062],["reviewer"]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, r0, map 185/0

No feedback and no findings. The drawing is the original's (230/0); only the places in the brief's table and the exits are changed.

## Changed

| table row | what I did |
|---|---|
| 1 (Tanners' Guild) | Room removed. The stairwell from the street to the walkway stays; its back wall is closed, on the event's own wall line. |
| 2, 4 to 16, 18 (houses, manor, tavern) | Rooms removed. The street wall runs on across each door. The tavern has a new wall along its front. |
| 19, 21 (Westgate, Eastgate) and 20 (north) | A wall across the way where the walkable floor ends. The way behind stays, its side walls at half opacity. |
| 22 (Residential Area) | A wall across the opening; the short strip past it is removed. |

## Left as it was

- Row 3: the inside of the stable, behind a shut door. The game map fills the building with gold (R-06).
- Row 17: a niche too small to draw.

## Not sure

- Five walkways seem to have been reached only through houses that are gone. The brief does not call them unreached, so their lines are not paler. If the reviewer agrees that nobody gets there, they need `data-unreached`.
- compose draws the dashed sides of the three closed ways at its usual strength, so they look darker than the half-opacity pieces beside them. I found no way to change that from the drawing: longer side walls of my own were drawn over with the same dashes.
- `svgq reach` counts the town and the three ways as islands, as there is no exit. `handoff.json` marks them as meant.
- The 12 loose ends lint names were there in the original.
""")

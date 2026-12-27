import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('d="M890,1389 L898,1392','d="M892,1390 L898,1392')
r('L894,1429 L885,1430"','L894,1429 L887,1430"')
r('L910,1376 L908,1372 L909,1371 Z','L910,1376 L908,1372 Z')
r('M910,1376 L908,1372 L909,1371 L909,1370','M910,1376 L908,1372 L909,1370')
open(p,'w').write(s)
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
d['small-pools-moved']['text']="Seven small pools beside a wall are moved 2 to 5 px away from it on purpose, so that the shore line and the wall do not touch: take the water shape from the drawn shore lines, not from the data. New in this run: wall-17 (F002) is a little smaller at its lower right, wall-16 lost one point, and the two ends of wall-3 stop inside the chamber's wall. water.pool-17 and the other two have to follow."
d['rock-bridge-drawn']['text']="The north-south tunnel crosses the cavern on a rock bridge, about 5 yalms up. The deck is floor-L1; the cavern floor and its two walls go on below it, the walls dashed in walls-hidden. Nobody passes from the tunnel to the cavern here on the level: it is a drop."
d['wall-holes-left-out']['text']="The narrow black holes round the west part of the cavern and round the south chamber are left out on purpose: the surveyor marks them as no floor, high in the wall, and the game map does not draw them. The drops report still names some."
d['west-exit-end']['text']="The way past the zone line is drawn as a short straight end to x 424. In the data it bends north to (380, 368); the game map does not draw that. Its sides are solid on purpose (data-covered=no): it is the same cave tunnel going on, and the game map draws both sides solid there."
d['south-end']['text']="The south tunnel ends at y 1471, the edge of this map's data, and is left open. The 36 px of floor beyond it, to y 1507, are not measured; they follow the game map, which lets both sides run on. They hold the map_d marker at (1184, 1484). The sides are solid on purpose (data-covered=no), as at the west exit. This answers F003 from the drawing's side."
d['south-end']['applies_to']['box']=[1163,1460,1205,1510]
h.append({"id":"cavern-tone","for":["decorator","reviewer"],"text":"The main height of the tone is set to 16 (mg tone) for F001, though most of the floor is at 9.8: so the cavern (about -1.4) is one step darker than the bridge over it, and all tunnels and rooms stay plain. The step at the cavern's east end, near x 1170, is the slope up to the east hall, no ledge.","applies_to":{"box":[812,1132,1182,1270]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Main height set to 16 with mg tone. At 14.5 the cavern came out in blotches and at 15 with ragged edges, as its floor is not quite level; at 16 the whole cavern is one step darker, and the deck, the tunnels and the rooms stay plain. The tone changes once on the slope to the east hall.","changed":[]},
{"id":"F002","reply":"fixed","text":"The lower right of wall-17 is moved up and left, and the hole in floor-8 with it. There are now about 5 px of floor between the two lines, and the pool stays clear of the clam. The decorator's water.pool-17 has to follow.","changed":["wall-17","floor-8"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Korroloka Tunnel, map 173/5, round r0

There was no feedback. Two findings are answered, and the drawing is checked against the style guide of today.

## Findings
- F001: the main height of the tone is now 16. The cavern is one step darker than the rock bridge over it; the tunnels and rooms stay plain.
- F002: the shore of the small south pool no longer touches the chamber's wall.

## Style guide
- Walls and floors: all rock, so natural lines and natural ground throughout. No change needed.
- Exits (E-02, E-03): the way past the south end is now 36 px long, as wide as the tunnel, and has sides. It was 23 px and had none (see F003). The way past the west exit has solid sides in place of dashes, as on the game map.
- South end: the west wall's last two points follow the data, 2 to 3 px further west.
- Holes and pits (W-11, W-12): none is marked. The dark patches are water, by the surveyor's look in 3D.
- Pools: the shore at the west end of the south chamber no longer pokes through the wall, and a small notch in the shore of the pool north of it is gone.

## Left out or moved on purpose
- The black holes high in the rock round the cavern and the south chamber, and the giant clam shells.
- The tunnel past the west exit, after a short end.
- Small pools beside a wall are moved 2 to 5 px off it.
- Drops of 1 to 3 yalms the report still names: from the last run, plants, bulges of the rock, or the holes. Not looked at again one by one.

## Unsure
- Small pools: the game map does not draw them, the pictures show them clearly. Drawn.
- The shore lines of pools inside the floor stay in the drawing, though the style guide gives the edges of ponds to the decorator. If the decorator draws edges too, one of the two should go.
- The floor past the south end (y 1471 to 1507) is not in this map's data.
- Door _4t3 lies on a giant clam; there is no doorway to open.
""")

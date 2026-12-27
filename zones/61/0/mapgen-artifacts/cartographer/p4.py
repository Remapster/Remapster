s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("1169,1107 1169,1118 1172,1130","1169,1107 1168,1114 1161,1120 1140,1121")
r("592,780 592,768 589,757","592,780 590,770 582,762 564,760")
r("783,1206 783,1216 787,1231","783,1206 783,1218 791,1226 808,1227")
open('scratch/build.py','w').write(s)
h=open('scratch/hand.py').read()
i=h.index("B('short-exit-ways'"); j=h.index("\n",i)
h=h[:i]+"B('bent-exit-ways',R,'The ways past z1p4, z1p8 and z1pc run straight on in the data, under a canyon or out to sea. Here they bend aside in the rock, so that their dashes do not cross a canyon wall, open floor or the coast.',[556,752,1180,1236]),"+h[j:]
open('scratch/hand.py','w').write(h)
open('out/report.md','w').write('''# Mount Zhayolm, 61/0, round r0

There were no remarks and no findings. This is the first drawing.

## What is drawn

- Main island: the canyons as natural floor, from the walkable floor, simplified. Short ways the game map shows openly have solid walls.
- Tunnels the game map leaves out, or shows only as stubs, are covered ways with dashed sides.
- Ramparts: laid floor with built walls, ramps up beside the turrets, and the five gates people pass under.
- Vozold Island and both islets: drawn by hand from the heights and the texture, as the traced lines have almost nothing there. Normal lines, as players do get there.
- Coasts: from the data where it has them, else from the game map. This includes the land in the south-west, south and south-east.

## Moved or left out on purpose

- The coast lies further out than on the game map at the east exit (z1p0) and on the south-east of Vozold, so that the tunnels stay on land.
- The ways past z1p4, z1p8 and z1pc bend aside in the rock. In the data they run straight on under a canyon or the sea.
- z1p2 has no floor past the exit: it would lie under open canyon floor.
- The ramps beside the turrets are drawn wider than they are, so that they can be read. The outer ends of the ramparts are cut shorter.
- The south islet is open floor, not a room, though the brief lists it behind a door (_1p7).
- The traced lines were used to look, not copied: the canyon walls follow the walkable floor's edge.
- Many short, steep banks inside the canyons have no line. Four have one, where the data shows a break in the walkable floor or a drop of about 2 to 2.6 yalm.

## Unsure

- z1pm: the tunnel passes under the north-west canyon, with its dashes showing through the canyon floor. It may be hard to read there.
- The tunnel north of the room at (1445, 735) ends at the edge of the data at (1456, 672). No exit is listed there, so it fades out.
- The canyon banks without a line: `svgq.py finish` still lists several hundred drops beside walked floor, most of them low; I looked at samples only.
- The floor on Vozold was checked against the pictures only; there is no walkable floor for it in the data.
''')

s=open('out/report.md').read()
s=s.replace("# Decorator, map 230/0, round r0\n","""# Decorator, map 230/0, round r1

## This round
- The floorplan changed at the west garden, the gate posts and the two balconies over Victory Square. Nothing of the decor or the labels had to move for it.
- The west garden now shows as grass, so its edge along the paved strip got the line the other lawns have; its tree moved 10 px east, clear of that line.
- The southern tree in each gate square moved 8 px north, as its trunk touched the wall.
- The balconies have no stairs down, as the handoff `lane-balconies` asks. The three treads in each lane before them stay: the lane climbs there.
- No findings were open for the decorator.

The rest is as in round r0:
""")
open('out/report.md','w').write(s)

import json
h=json.load(open('out/handoff.json'))
k={e['id']:e for e in h}
def e(i,box,t): return {"id":i,"for":["reviewer"],"text":t,"applies_to":{"box":box}}
out=[
e("ponds-filled",[585,895,1560,1500],"The remark ticket-2026-12-31 is done: twelve ponds in rm-f-pond, each on the cartographer's outline: the big chamber, the small pond west of it, the way to 176/5, the hall, the foot of the seven crossings, and the south-west pool in its larger shape. The game map and the 3D view show no water at most of them; by W-12 the floor data decides. The puddles of about 23 square yalms and less stay floor. This replaces the older entries wet-ground-not-drawn and south-west-pool-dry-in-3d."),
e("one-way-drops",[585,940,1560,1345],"Eight red arrows, one on each ledge: the seven crossings and the north end of the way to 176/5. All eight are at 0.65 of their size now; the ticket names that size for the same drops on 176/3. Each head lies over the edge of the pond at the foot, where people land. The game map shows neither the ledges nor arrows. The data shows only that nobody walks up; that people can jump down is read from the shape of the slopes. The arrow in the tunnel in I-7 has its own entry (tunnel-steps-arrow)."),
e("mounds-out",[920,940,1485,1450],"The 13 mound circles are gone on purpose. They are low mounds people can stand on, which have no outline of their own (W-08 on the dungeon page), and the cartographer's shore lines now draw them as islands and spits in the ponds. This settles the older question low-mounds."),
k["no-names"],k["tunnel-steps-arrow"]]
json.dump(out,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 176/4, round r0 (regeneration ticket)

- **ticket-2026-12-31**: done. All the places it names are filled in the pond colour: the big chamber, the way to 176/5, the hall, and the foot of the six drops. Three more follow the cartographer's new outlines: the foot of the seventh drop (E-10), a small pond west of the big one (K-7), and the south-west pool (E-11), which is larger than before. Islands in the ponds stay floor.
- **Arrows at the drops**: they stay, at 0.65 of their size, as the ticket says of map 176/3. I made the seventh crossing and the way to 176/5 the same size, so that all eight match.
- **Mounds**: the 13 circles are out. The shore lines now draw the same mounds as islands and spits, and a low mound people can walk over has no outline of its own.
- **steps-arrow**: done in the last run and unchanged: one red arrow in the tunnel in I-7, no stair lines.
- **Labels**: none. The game map prints no names and the map has no exit to another zone.

## Unsure

- I could not look at map 176/3 from here. The arrow size is taken from the ticket.
- The ticket names only the six drops for the arrow size. The same size at the seventh and at the way to 176/5 is my choice.
- That people can jump down at the seven crossings and at the way to 176/5 is read from the shape of the ground. Only the four steps in I-7 were tried in the game.
''')

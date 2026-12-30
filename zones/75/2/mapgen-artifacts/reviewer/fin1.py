import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-8":"unchanged: teleporter chamber, _23j and ring corridor right","J-8":"unchanged: _23f open, chamber and corridors join"})
d['coverage']['G-7']+='; a 2 px dark stub at (843,833), raised for compose'
d['coverage']['I-7']+='; the same stub at (1205,833)'
d['summary']="The map now has what the regeneration ticket asks for: the curved ends of the two north halls, which nobody gets to, have walls at half opacity, while the ledges and halls keep full strength. Every way is open and nothing else changed. One blemish of 2 px at a joint is left, for compose."
d['changes']=[{"id":"F004","status":"fixed","why":"wall-1.2 and wall-56.2 are at half opacity in map.svg; the hall's walls and both ledges keep full strength, the floor stays and no point moved. It is no duplicate of F003: that one was about corners in the arcs, which are still smooth, and this one about ground out of reach."}]
d['new']=[{"role":"compose","cell":"G-7/a1","box":[841,832,845,836],"ids":["wall-1.1","wall-56.1"],"severity":"low","category":"design","title":"A dark stub of 2 px at the foot of one pale wall of each curved end",
"text":"At (843,833) the pale wall-1.2 ends in a full-strength stub about 2 px high above the hall's line. At its other end, (949,836), it meets the line cleanly. In map.svg the stub is the corner piece that compose adds to the end of wall-1.1: it goes up to y 832.8, the way wall-1.2 runs on. Right: no corner piece in the direction of a line with data-unreached, so that the pale wall is pale down to the hall's line. Also in: I-7, at (1205,833), from wall-56.1. The drawing itself is right; the cartographer has nothing to change."}]
json.dump(d,open(p,'w'),indent=1)
s=open('out/report.md').read()
a=s.index('## Routes'); b=s.index('## What I am unsure of')
mid=s[a:b].replace('The curved end in G-6 looks like a part to get to: raised.','The curved end in G-6 is pale and shut off by its ledge: clear since r1.').replace('The same, raised for I-6.','The same for I-6: clear since r1.')
open('out/report.md','w').write('''# Review r1 for regeneration ticket #329, Bhaflau Remnants, map 75/2

F004 is fixed, and with it the ticket. One new finding (low, compose): a dark stub of 2 px at a joint in G-7 and I-7. The 14 cells this review needed were looked at; the other 11 did not change since r0.

## The ticket

The curved ends of the two north halls (G-6, I-6) now read as a part nobody can reach (F-03): their walls are at half opacity, and the ledge towards the hall is dark, with its shadow below. No red arrow stands there, rightly: `stops.geojson` has an unseen wall along the whole edge that stops people both ways.

F004 is no duplicate of F003. That one was about corners in the arcs, this one about ground out of reach.

'''+mid+'''## What I am unsure of

- **Floor or no floor in the curved ends.** The ticket objects that they are drawn as floor. The floor is still there, as F-03 and the game map have it; only the walls are paler. F-03 also says an editor decides where the data and the game map disagree. If the editors want bare paper there, they must say so.
- **The unseen wall** comes from a simulated walker. Nobody has tried it in the game, as far as this folder says.
- **Other maps of the zone.** Halls of the same shape there (F003 names 75/5) should get the same drawing; I cannot see them.
- **Plinths, column and teleporters** still need a comparison with 75/1 and 75/4 (F001, F002).
''')

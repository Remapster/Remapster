import json
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Report, map 143/1, round r0\n\nFirst drawing. There were no remarks and no findings.\n","""# Report, map 143/1, round r1

## This round
- F001: right, and fixed. Four tunnels now end in a rounded wall on each side of a heap of rock, at (928,972), (968,992), (992,907) and (1148,992). The floor between the ends is out. In r0 I took the floor under the rock for a way through.
- The fifth heap, at (972,1056), stays open because the game map leaves a gap there. In the data it blocks the tunnel as much as the others.
- Every part of the mine can still be reached, also in a test with the fifth heap closed.
""")
r("- Five narrow places between boulders are open. The game map closes two of them, at (928,972) and (968,992).\n","")
r("- Whether people really get through at (928,972) and (968,992). The data says so; nobody has tried it in the game.","- Whether people get past the heap at (972,1056), and so whether the straight way from the exit to the water hall is open. Nobody has tried any of the five in the game.")
r("See the end of the round: reach and doors are fine.","reach and doors are fine.")
r("the tower, the boulders and low shelves","the tower, the boulders, low shelves and the part of the exit tunnel that is left out")
open(p,'w').write(s)
json.dump([{"id":"F001","reply":"fixed","text":"You are right, and I have no proof of a way through: the floor of level 0 there is the ground under the rock. The tunnel now ends in a rounded natural wall on each side of the heap at (928,972), (968,992), (992,907) and (1148,992), with the floor between left out. reach finds every part of the mine connected. The fifth heap, at (972,1056), stays open: in the data it blocks the tunnel as much as the others, but the game map leaves a gap there, and that is the only reason. With it closed too, reach still finds everything connected. The handoffs heaps-closed and heap-open replace pinches-open.","changed":["floor-1","wall-t5205d","wall-t46d40","wall-1","wall-4","wall-t95f6b","wall-teeaaa","wall-t23648","wall-5","wall-t1c20a"]}],open('out/replies.json','w'),indent=1)

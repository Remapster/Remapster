import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and nothing is open. The chamber in F-4 now reads as shut and out of reach, the west pool is clean at the tunnel mouth, and the ways, exits and one-way drops can be followed without doubt."
d['changes']=[{"id":"F003","status":"fixed","why":"wall-56 and wall-57 close both mouths from wall to wall at the bars, wall-12 and wall-54 between them are pale, the floor stays, and the tunnels outside keep full lines."},
{"id":"F004","status":"fixed","why":"At zoom 8 no scrap and no spike is left: the water reaches the wall west of the mouth, and floor-9 follows the edge line across it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r1, map 153/1 (regeneration ticket)

The 19 cells near the changes were looked at; r0 looked at all 66. F003 and F004 are fixed, there is no new finding, and nothing is open. The three remarks are followed, and floor-5 is there as changed on master.

"""+r[i:]
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("- Middle hall to the west hall: F-6, E-5, E-6. Clear.","- Middle hall to the west hall: F-6, E-5, E-6, and through the shallow stream in E-5 or D-5 to its north and west side. Clear: the 3D view shows low banks and a flat bed, and the light edge does not read as a wall.")
sub("Raised: root bars at both mouths of the chamber close it.","Raised in r0, fixed: root bars close the chamber, and both stubs now end at a wall line.")
sub("- reach names two islands, the tunnels below ledge-7 and ledge-8. The handoffs passage-drop-west and passage-drop-south explain them, and I agree.","- reach names four places, all meant: the tunnels below ledge-7 and ledge-8 (passage-drop-west, passage-drop-south), the shut chamber (chamber-bars) and the halls between the two streams (stream-crossing). I agree with each reason.")
sub("The last review passed it as open, and nobody","The review of 2026-12-27 passed it as open, and nobody")
open('out/report.md','w').write(r)

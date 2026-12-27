import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and reads well. The west hall now fades out at its open end, the hole has a natural line, and the four floor plates have their inner rings. One small blemish for compose is left: a faint band at the tunnels' exit lines."
d['new']=[]
d['changes']=[
{"id":"F002","status":"fixed","why":"Both walls of the west hall now narrow to a point and fade out at the open end, seen at zoom 12. The cartographer's floor-9 in context brought it about."},
{"id":"F003","status":"open","why":"The faint band is still there at x 1066 from wall to wall, seen at zoom 16; nothing changed at this spot."},
{"id":"F004","status":"fixed","why":"disc-1 to disc-4 each have a second circle of radius 5 at the centre, seen in H-7, K-7, K-8 and I-9."},
{"id":"F005","status":"fixed","why":"wall-t3d805 is a natural line now, closed and filled up to it. It lies against both hall walls, with no strip of floor between them and nothing poking out past them."},
{"id":"F006","status":"fixed","why":"Floor and walls fade out over the last 27 px. That is less than the 32 px asked for, but the fade is whole, and the cartographer's reason for it is good: the tunnel's wall is too near."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 208/4, Quicksand Caves, after the zone review

The 24 cells of this review looked at. F002, F004, F005 and F006 are fixed. F003, low and for compose, stays open. Nothing new.

## Unsure of

- **The one-way drop in the north tunnel (F-4).** The map says that people can come in from the Chamber of Oracles there but not go back that way. This rests on the height map and 3D: a rock face of 1.5 to 2 yalm. The walkable floor runs across it, but over a boulder beside it too. Somebody who can walk there in the game could settle it. If people can climb it, ledge-1 and one-way-1 should go.
- **The hole in the west hall.** Taken as a way down only, after the surveyor. The data does not say so.
- **Likeness to maps 3, 5 and 7.** F004, F005 and F006 ask for the same drawing as there. My data shows map 4 only, so I judged them by what the findings say, not by those maps.

## Looked at and fine

- lint's two slivers of floor-5, 2 px wide north and south of the hole, lie under the lines of the hole and the hall. No floor shows there at zoom 16.
- reach lists exit z5su and two islands. All three are meant, and the reasons hold.
- doors, labels and decor-check are clean.
""")

import json
R='out/'
H=json.load(open(R+'handoff.json'))
W=" The line across the end is the drop (W-05), not a shut exit: the way out is the door at the top of the stairs, and the exit's arrow shows it."
T={'north-left':"The stairway ends at the corridor's north wall, as on the game map. In the data it goes on over the corridor for about 16 px, up to the door, 24 yalms above; that piece is left out so that the corridor reads as open."+W,
'west':"The stairway ends just before the corridor, as on the game map. In the data it goes on for about 10 px more, up to the door, 24 yalms above the hall."+W,
'southwest':"The stairway ends at the corridor's wall, as on the game map. In the data it goes on over the corridor for about 20 px, up to the door, 24 yalms above; that piece is left out so that the corridor reads as open."+W,
'south-left':"The stairway is drawn to its real end at the door, 24 yalms above the hall."+W}
for e in H:
    for n,t in T.items():
        if e['id'] in ('exit-stairs-end-'+n,'exit-stairs-end-'+n+'-mirrored'): e['text']=t
json.dump(H,open(R+'handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"Each of the six stairways now has one straight wall line across its end, from side wall to side wall. F-4 and J-4: wall-107 and wall-108 carry the corridor's north wall on along y 472 to the stairs' outer wall. C-8 and M-8: wall-105 at x 408 and wall-106 at x 1640. G-13 and I-13: wall-109 and wall-110 at y 1694. Nothing else in the drawing changed: the corridors and halls are as open as before, and the stairs in D-3 and L-3 stay open. The handoff now says that these lines are the drop and not a shut exit.",
"changed":["wall-105","wall-106","wall-107","wall-108","wall-109","wall-110"]}],open(R+'replies.json','w'),indent=1)
t=open(R+'report.md').read()
i=t.index("Two findings"); j=t.index("## What is drawn")
t=t.replace("round r1","round r2",1)
i=t.index("Two findings"); j=t.index("## What is drawn")
t=t[:i]+"""One finding, fixed. There are no remarks.

- F004: the stairways in F-4, J-4, C-8, M-8, G-13 and I-13 now have a wall line across their end, as the floor past it lies 24 yalms below. Only these six lines are new.

"""+t[j:]
i=t.index("- The stairways that end open"); j=t.index("- The height tones")
t=t[:i]+"""- Eight stairways are now closed at the top by a line (the drop, or the corridor's wall in D-12 and L-12). Only the exit's arrow tells a player that the way out is there, so each arrow should stand close to its stairs.
- The two stairways in the south still reach their real end over the hall, about 10 px further than on the game map.
"""+t[j:]
open(R+'report.md','w').write(t)

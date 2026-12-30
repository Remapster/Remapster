import json
json.dump([
 {"id":"F002","reply":"fixed","text":"The brown arrow is gone. A small rm-one-way (size 0.3, the least L-06 allows) stands in the mouth, at (1505, 1010), and points south into the tunnel, its tail on the side of Qulun Dome. It is 11 px north of the exit's own point, because the way narrows there and the head touched the west wall. The name stays and stands 24 px nearer to the mouth, now that no arrow lies between them. About 1.5 px stay free on each side of the head, not the 2 px of E-09.","changed":["one-way-z434","exit.zone_line:z434"]},
 {"id":"F003","reply":"fixed","text":"A small rm-one-way (size 0.3) stands in the mouth, at (1704, 993), and points west, the way people go. The brown arrow and the name are as they were. About 1.5 px stay free on each side of the head, not the 2 px of E-09: the way is too narrow for more at the least size.","changed":["one-way-z432"]},
],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='no-decor':
        e['text']=e['text'].replace('decor.svg has no shapes on purpose.','decor.svg has only the two red one-way arrows, on purpose.')
h.append({"id":"one-way-arrows","for":["reviewer"],"applies_to":{"box":[1490,980,1720,1030]},
 "text":"The red arrows at z432 and z434 have the least size L-06 allows, 0.3. The ways are about 9 px wide between their wall lines, so about 1.5 px stay free on each side of the head, not 2."})
h.append({"id":"passage-one-way","for":["reviewer"],"applies_to":{"box":[1440,995,1490,1030]},
 "text":"The brief also marks the passage to 147/1 at (1471, 1008) as 'people only leave here', set by hand and not exact. It has no red arrow: E-09 speaks of exits, this is a passage to another map of the zone, and neither the ticket nor a finding asks for one. If the rule is meant for passages too, one is missing there."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Beadeaux, map 147/15, decorator, r0

This run is for the ticket on one-way exits (#177). There were no remarks.

- **F002, exit z434, people only arrive**: fixed. The brown arrow is gone, and a small red one-way arrow in the mouth points south, into the tunnel. The name Qulun Dome stands 24 px nearer to the mouth.
- **F003, exit z432, people only leave**: fixed. A small red one-way arrow in the mouth points west, the way people go. The brown arrow and the name are as before.
- **The rest** is as it was: the two red arrows are the only decor. The game map shows no water, landmarks or names inside this map, and the slopes have no steps.

Unsure of:

- Both red arrows have the least size allowed (0.3), and still only about 1.5 px stay free on each side of the head, where the style guide asks for about 2.
- The passage to map 147/1 at (1471, 1008) is also marked as one way, people only leave. It has no red arrow, as the rule speaks of exits and the ticket does not name it.
- z432 and z434 lead to the same zone, about 201 px apart. They keep two labels.
- The two steam vents in the east chamber are left out, as the game map does not show them.
""")

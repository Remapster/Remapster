import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='corridor':
        e['text']=("The corridor is one floor at about 6.4 yalm. The black strip at x 332 to 336 is only its dark colouring, no gap or pit. "
         "At x 359.6 stands a two-leaf door in a frame, across the corridor from y 250.3 to 261.7 (meshes way_door, way_gate). The brief's list of doors leaves it out. "
         "The previewed wall line across the south half at x 359 is one leaf of it: draw an opening there, with the frame at the sides if at all. "
         "The preview also closes the east end at x 382; the brief sets the exit to Promyvion - Holla at x 375.5, by hand, so that end should be open.")
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a="- In the preview, wall lines close the corridor's east end and cross half of it at x 359. They are left for the cartographer."
assert a in s
s=s.replace(a,"- A two-leaf door stands across the corridor at x 359.6. The brief does not list it. The exit to Promyvion - Holla is set by hand beyond it, so it is taken as a way that opens.\n- In the preview, a wall line closes the corridor's east end and another follows one leaf of that door. They are left for the cartographer.")
open(p,'w').write(s)

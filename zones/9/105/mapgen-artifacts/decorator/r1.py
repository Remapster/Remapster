import json
json.dump([
{"id":"F001","reply":"fixed","text":"lift-plate has no fill now, so the hall's floor shows, and its outline is the light line of the rings round it (rm-s-stair). It is on the layer stairs, as the rings are: compose leaves this class out on landmarks. Place and size are the same; pillars, rings and name stay.","changed":["lift-plate"]},
{"id":"F002","reply":"fixed","text":"The leader is one straight slanted line from the plate to the spot under the name; the short upright piece is gone.","changed":["lift.elevator"]}
],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace(', round r0','').rstrip()+'''

## Round r1
- F001, fixed: the lift plate shows the hall's floor and has a light line like the rings.
- F002, fixed: the leader of Elevator is one straight line, without the hook at its top.
'''
open(p,'w').write(s)

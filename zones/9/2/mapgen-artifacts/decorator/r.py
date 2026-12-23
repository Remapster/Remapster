import json
json.dump([
{"id":"F002","reply":"fixed","text":"A red one-way arrow (line and tip) now points into each hole from the north-west, inside the dashed square of the lower room.","changed":["drop-west","drop-west-tip","drop-east","drop-east-tip"]},
{"id":"F001","reply":"partly","text":"The leader now starts with a dot in the middle of the lift, and the label's lighter type sets it apart from the walls. It still passes the north-east stairhead. A steeper line that leaves it free was tried: it cut through the north-east balcony's walls and the room north of it, which read worse.","changed":["shaft.lift"]},
{"id":"F003","reply":"fixed","text":"Lift is now type door. The triangle lift-down is taken out; the circle stays as it was.","changed":["shaft.lift","lift-down"]}
],open('out/replies.json','w'),indent=2)
p='out/handoff.json';d=json.load(open(p))
for e in d:
  if e['id']=='lift-added': e['text']="The game's map draws the shaft as an empty circle and names nothing in it. The small circle and the label Lift are added on purpose: they mark lift @091 down to map 9/0. The leader starts with a dot on the lift, crosses the shaft's own rings and passes out at their north-east corner, (1065, 983); the shaft has no room for the word."
json.dump(d,open(p,'w'),indent=2)
p='out/labels.json';d=json.load(open(p))
d['labels'][1]['note']+=". Type door, as on the zone's other maps (F003)"
json.dump(d,open(p,'w'),indent=2)
p='out/notes.md';s=open(p).read()
s=s.replace("a disc with a triangle pointing down","a plain circle")
s=s.replace("nothing here shows that people can jump there.","nothing here shows that people can jump there.\n\n## Round 2\n\n- F002: red one-way arrows into the two holes.\n- F001: the Lift leader starts with a dot. It still passes the north-east stairhead; the other route tried was worse.\n- F003: Lift is set as type door, and the triangle is gone.")
open(p,'w').write(s)

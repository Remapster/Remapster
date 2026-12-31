import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and easy to read: one paved hall with twelve pillars, closed in the north by the great crystal, and a stepped corridor from its south door to a shut stone door. Walls, floor, pillars and steps lie where the data has them, and all checks are clear. No findings."
c=d['coverage']
s="; in 3D the crystal stands there from wall to wall and runs out past the walls, as drawn; its jagged back edge is the decorator's own, as the model has no back"
for k in('G-4','H-4','I-4'): c[k]=c[k].replace("; the crystal's back edge is checked in 3D","")+s
c['I-12']="corridor walls straight, steps match the height map; the end is closed at the stone door, which in 3D fills the way from side to side (E-01)"
c['I-13']="only the wall line at the stone door; the back of the door frame behind it is rightly left out"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)

import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['K-6']=d['coverage']['K-6'].replace('about 14 px','about 18 px')
d['coverage'].update({"I-11":"unchanged and clean; the sea between the tip and the islet shows no jump, F016","I-12":"unchanged: islet lines at full strength, no jump and no key, F016"})
d['summary']="The teleport to Aht Urhgan Whitegate has its name now, clear of everything, and nothing else changed. What is left is for compose and data: two map numbers and three signs on walls, two square wall ends, and the jump to the south islet."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F013","status":"fixed","why":"Aht Urhgan Whitegate stands north-west of the room on two lines, type door, small and pale, without arrow; it is clear of the volcano, the covered way and Halvung. The reason for not taking the north-east is good."},
{"id":"F007","status":"open","why":"unchanged: wall-8 at (984, 1012) and wall-9 at (1080, 951) still end square. For compose."},
{"id":"F014","status":"open","why":"unchanged: the number of z1p6 lies across wall-1 and that of z1p0 on the coast wall-112. For compose, as mapgen places the numbers; this is the part of the ticket that is still missing."},
{"id":"F015","status":"open","why":"unchanged: the signs of z1p6, z1p4 and z1pg still lie on wall-1, wall-33 and wall-89. For compose."},
{"id":"F016","status":"open","why":"unchanged: neither the dashed line nor the key between (1152, 1327) and (1150, 1492) is on the map. For data."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
a=s.index('## The ticket')
s='''# Review r1 of map 61/0, Mount Zhayolm

12 of 12 cells looked at. The one finding for a role is fixed, and nothing is new. What is open is for compose and data, so nothing sends the map back.

| finding | for | severity | now |
|---|---|---|---|
| F013 | decorator | medium | fixed: the teleport to Aht Urhgan Whitegate has its name |
| F014 | compose | medium | open: the numbers of the signs z1p6 (G-7) and z1p0 (M-7) lie on a wall and on the coast |
| F016 | data | medium | open: the jump from the south tip to the south islet is not shown |
| F015 | compose | low | open: the signs of z1p6, z1p4 and z1pg lie on walls |
| F007 | compose | low | open: wall-8 and wall-9 end square |

The ticket is met for seven of the nine numbers. F014 is the rest of it.

'''+s[a:]
s=s.replace("The teleport in the room has no name, raised.","The teleport in the room has its name since r1. Clear.")
s=s.replace("I did not see it in the pictures.","I did not see it in the pictures. The new name stands beside the room, so it is right even if the place is a few px off.")
open('out/report.md','w').write(s)
print(len(d['coverage']))

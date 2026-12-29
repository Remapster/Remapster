import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='great-hall-bank':
        e['text']="Corrected in r1 (F001): the north-west corner of the great hall lies 10 yalms lower (180) than the rest (190), and people cannot walk up between them there. The foot of the L-shaped bank stands upright for about 2.7 yalms and has a ledge now (ledge-t651b4); above that the bank slopes at about 48 degrees to the higher floor, plain and without a line. No stairs. On this map the corridors by the middle hall join the two floors. Not measured: whether people can drop down over the ledge from the higher floor, which decides about a one-way arrow (E-09). The main floor height stays at 171, so that the tone shows the lower corner."
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right, and my note was wrong. The profile jumps from 180.15 to 182.91 at x 1155 and at y 1155, and your 3D view shows the upright foot at the far wall. I found nothing in the data that shows people climb it. Added one built line from the north wall at 1155,1082 to 1155,1155 and on to the west wall at 1082,1155, without the two short ends and the ornaments. The floor stays on both sides. The handoff item great-hall-bank is corrected for the decorator.","changed":["ledge-t651b4"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("round r0\n\nThere were no remarks and no findings.","rounds r0 and r1\n\n## Round r1\n- F001, fixed: the foot of the bank in the great hall has a ledge now (ledge-t651b4). It stands upright for about 2.7 yalms, which I had taken for an error of the height map in r0. The handoff is corrected.\n\nThere were no remarks.")
s=s.replace("- A line along the bank in the great hall: people can walk up it.\n","- A line along the top of the bank in the great hall: above its foot it is a slope.\n")
s=s.replace("- The foot of the bank: the height map reads a jump of 2.7 yalms, 3D shows an even slope. If people cannot walk up it, it needs a ledge.","- Whether people can drop down over the ledge in the great hall, which decides about a one-way arrow.")
s=s.replace("lists these spots, the bank and the ornaments","lists these spots and the ornaments")
open(p,'w').write(s)

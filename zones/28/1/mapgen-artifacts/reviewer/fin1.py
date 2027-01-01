import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-10":"A full-strength wall line now closes the way at y 1290 and joins both sides; the stones lie clear of it, pale walls behind.","J-10":"Passage to 28/2 open and fading out as before; clean.","I-11":"Pale corridor behind the southeast rubble unchanged; its ends at x 1120 are still square (F001)."})
d['summary']="The three ways closed by rubble now each have a wall line across them, with the stones clear of it and the pale walls kept behind, so the ticket's main point is met. What is left is low: nobody has compared the stones with those on 28/2, and the pale walls still end square."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Looked again in G-5, I-6 and I-11: the pale walls still end square; the stub in F-9 has not changed. It is for compose and low."},
{"id":"F002","status":"fixed","why":"A wall line at full strength runs across each way, at y 764, 890 and 1290, and joins both side walls with no gap and nothing poking out. The pale walls and the floor behind are as before, and the doorways to the halls are still open. Drawing it as one line with the side walls is fine."},
{"id":"F003","status":"open","why":"The part about the new wall line is done: the stones lie on both sides of it and leave it free. The comparison with 28/2 (Z-01) is still to do. Neither the decorator's folder nor mine holds that map, so the decorator cannot do it as things are: somebody who has both maps must compare them, or the decor.svg of 28/2 must be put in the decorator's folder."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('# Review'); a=r.index('## Routes')
r='''# Review r1, map 28/1 (Sacrarium), for the ticket on the rubble

The map now has the wall lines the ticket asks for: one across each of the three ways closed by rubble (G-6 at y 764, I-7 at y 890, I-10 at y 1290). The floor and the pale walls behind stay (F-03). Nothing new was found.

- **F002, cartographer:** fixed.
- **F003, decorator, low, open:** the stones lie clear of the new lines, but **the ticket's last point is not settled**: nobody has compared them with those on 28/2 (Z-01). Neither the decorator's folder nor mine holds that map.
- **F001, compose, low, open:** the pale walls still end square at the edge of the data (W-10).

Checked in this round: the 17 cells at and next to the changes. Reach, doors, drops, labels, leaders and the decor check are clean; the land behind the three lines is out of reach on purpose. What lint lists is the same as before: doorways, the free ends of the partitions and the pale walls.

'''+r[a:]
r=r.replace("the stones do not close the way on the picture. Raised.","the wall line closes the way, the stones say why. Cleared up in r1.").replace("as in the north. Raised.","as in the north. Cleared up in r1.")
r=r.replace("so I could not compare the two maps. Somebody who sees both must.","so I could not compare the two maps. Somebody who has both must, or 28/2's decor.svg must be put in the decorator's folder.")
r=r.replace("The last review found no floor at its foot; I did not look into it again.","The review of 2026-12-27 found no floor at its foot; I did not look into it again.").replace("as the last review did (W-10)","as the review of 2026-12-27 did (W-10)")
open('out/report.md','w').write(r)

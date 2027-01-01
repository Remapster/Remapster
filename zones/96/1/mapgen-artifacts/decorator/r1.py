p='out/report.md'; s=open(p).read()
s=s.replace('round r0 (regeneration ticket)','round r1 (regeneration ticket)',1)
s=s.replace('- **west-valley-open**: done.','''- **Round r1**: the decor and the labels are as in r0. The new drawing has 24 short rock steps in the fields in place of five low walls. None touches a landmark, hill, arrow or label. They get no red arrow, as the cartographer's note field-steps says that people walk round each.
- **west-valley-open**: done in r0.''',1)
s=s.replace('Nothing else in the decor or the labels changed in this round.','Nothing else in the decor or the labels changed in r0.',1)
open(p,'w').write(s)

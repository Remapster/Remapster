import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='shrine-one-name':
        e['applies_to']={'box':[840,760,1345,1600]}
        e['text']="All seven ways into The Shrine of Ru'Avitau share one name; each has its own arrow at the dome. With its number the name fits nowhere at the dome or the ring, so it stands south of them, in I-12, with a leader into the dome. exit.zone_line:z3m4 now carries the name; z3m0 is an arrow only. The anchor of z3m4 is 80 px from its exit, in the dome, for the leader's dot, and a gap of -80 keeps its arrow at the exit. The arrow of z3m0 is as before. The leaders check says 'ends on no drawn floor': the dot is in the dome, a landmark with no floor. Please check that the link of z3m4 is right on the finished map."
    if e['id']=='arrows-without-name':
        e['text']="The labels z3m0, z3mc, z3mi, z3mo, z3mu, z3m2 and z3m8 have an empty text on purpose: they are arrows only. z3m2, z3m4 and z3m8 are added by the decorator, as the generated labels had merged them; z3m4 has the shrine's name. Please check that an exit without text keeps its link on the finished map."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([
{"id":"F005","reply":"fixed","text":"The name is now The Shrine / of Ru'Avitau with Map #1, #2 close under it, in I-12, from 1120,1475 to about 1340,1597, between two grid lines and clear of every line. Two lines bring it nearer than the one-line place you tried. A leader goes from the dome through the open south side of the ring and crosses only the dome's edge. To keep the arrow of z3m0 at the entrance I put the name on exit.zone_line:z3m4: the line of its arrow runs through clear space in the dome, so its anchor could move to 1056.6,1041.1 for the dot, and a gap of -80 keeps its arrow where it was. z3m0 is now an arrow only, unmoved.","changed":["exit.zone_line:z3m4","exit.zone_line:z3m0"]},
{"id":"F002","reply":"fixed","text":"Each rib is now two lines, a narrow band from the end of its spoke at the dome's edge that opens and ends on the circle dome-top. dome, dome-top and dome-seam are as they were.","changed":["dome-rib-nw","dome-rib-ne","dome-rib-w","dome-rib-e"]},
{"id":"F003","reply":"fixed","text":"The outer circles have a radius of 4.5 px, the inner ones 1.5 px, at the same middles. Floor shows all round, about 1 px at the narrowest place beside the ledge.","changed":["plinth-south-terrace-w","plinth-south-terrace-e","plinth-south-terrace-w-in","plinth-south-terrace-e-in"]}
],open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, round r0

For the regeneration ticket about the number under exit names (#92). Only The Shrine of Ru'Avitau has a number on this map.

- F005, fixed: the shrine's name and its number now stand in I-12, clear of every line, with a leader into the dome. No nearer place is free. The name is on exit z3m4 instead of z3m0, so that the leader's dot has clear space; all arrows are where they were.
- F002, fixed: the dome's ribs are two lines each and end on the middle circle.
- F003, fixed: the two plinths on the south terrace are smaller and stand free of the ledge.
- All other names, landmarks, stairs and decorations are unchanged. The labels check finds all 23 labels clear.

Unsure:
- The shrine's name is about 430 px from the dome and near the Hall of the Gods; the leader has to tell whose name it is.
- The leaders check notes that the leader ends on no drawn floor. It ends in the dome, which is a landmark without floor.
- Seven exits are arrows with an empty text, and the anchor of z3m4 is 80 px from its exit. Their links on the finished map need a check.
- The plinths have only about 1 px of floor on the side of the ledge.
""")

import json
p='out/handoff.json'; d=json.load(open(p))
e=next(x for x in d if x['id']=='outer-cliffs')
old="except the inner lines of the mesas and the height at (745, 1045) beside the field, which stay dark."
assert old in e['text']
e['text']=e['text'].replace(old,"and so are the closed ring wall-t0286c at (745, 1045) and the small ring wall-30 at (1152, 922) on the rock (ticket-2026-12-31). The ring wall-t0286c touches the field's dark edge near (746, 1026); the dark line lies on top. The inner lines of two mesas, wall-t38756, wall-tf0c29 and wall-29, stay dark: the ticket does not name them.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Cartographer's report, Xarcabard (112/0), round r0

A run for a regeneration ticket, opened by hand. One remark, no open findings.

## The remark

- ticket-2026-12-31: done. The closed ring wall-t0286c (F-8) and the small ring wall-30 on the rock (I-7) are pale now (data-unreached="1"). Their shape and place are as before. The data has no floor that people reach on either.

## Kept

- F001, F003 and F004, and everything else in the drawing.

## What the checks still list

Nothing here was changed in this round.

- Loose ends: 35, most of them far cliffs that end in the open and ledges that fade out into a slope.
- Reach: one sliver of 10.5 square yalms in I-7/c1, where two cliff lines nearly meet. The ends of tunnels are marked as meant in the handoff.
- Drops with no line: 54 beside walked floor, the tallest 6.1 yalm. Not looked at one by one in this round.

## Unsure

- The inner lines of two mesas are still dark: wall-t38756 at (960, 968), and wall-tf0c29 and wall-29 round (1085, 975). They stand on high ground nobody gets to, as wall-30 does, so W-06 may want them pale too. The ticket names only two rings, and Xarcabard [S] (137/0) is not in this folder to compare. An editor or the reviewer may decide.
- From earlier runs: the widened pits make the ways between them narrower than they are, about 8 px at (656, 1006); the structures on the field are not drawn; the Uleguerand mouth is very small.
""")

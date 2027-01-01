import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='marker-places']   # both markers now stand on drawn floor
for e in h:
    if e['id']=='machines':
        e['text']=("Two devices, the same as in 14/1 and 14/3 (ticket-2026-12-31). The shell behind each is now drawn in the walls as a pointed horseshoe, "
        "closed, bare paper inside: point at 935,960 and 935,1088, horns at x 899, inner side 17 px from the middle of the disc. It replaces the narrow tongue at x 910 to 936. "
        "For the decorator: the ring goes round 894,960 and 894,1088, about 14 px in radius, and fits inside the shell; draw no tongue or second shell. "
        "The doors _0e5 and _0e6 of the data are half a yalm in size and sit on the front of the shells: no doorways, so no opening.")
        e['applies_to']={'box':[872,932,940,1116]}
    if e['id']=='side-recesses':
        e['for']=['decorator','reviewer','editor']
        e['meant']=True
        e['text']=("The two side spaces beside the landing are now drawn as floor (ticket-2026-12-31); 14/1 has the same ones. Their floor is at 43.2. "
        "A sill 2.3 yalm over the hall floor closes them to the west, and a rim 0.6 to 1 yalm over the landing closes them on that side, so both sides have a line and no opening. "
        "Lines are at full strength, as the floor data joins them to the hall. Not tried in the game: can anybody get over the rim from the landing? If nobody can, F-03 asks for paler outer lines, on 14/1 as well.")
        e['applies_to']={'box':[986,942,1040,1106]}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Hall of Transference, map 14/2, round r0 (regeneration ticket)

There is no open finding. One remark, ticket-2026-12-31: it holds in both parts, and both are carried out.

## ticket-2026-12-31

I set 3D views of 14/2 beside views of 14/1 and 14/3 from the matching spots. The devices, the stairs and the side spaces look the same in all three halls; 14/1 lies about 40 yalm lower, 14/3 about 40 yalm higher and turned to face north. The floor data and height maps here are of 14/2 only, so the other two halls were compared by 3D view alone.

- **Devices.** Each has a wall about 2.5 yalm high round the east side of its disc, which comes to a point behind it. The drawing had only a narrow tongue there. It is now a pointed shell, `wall-td4a2f` and `wall-t6c7a0`. The ring is the decorator's.
- **Side spaces.** They are real: floor at 43.2, about 14 square yalm each as drawn, reaching east behind the pillar. They are now floor with an outline, `wall-101` and `wall-102`. The sill towards the hall and the rim towards the landing stay closed lines.
- The remark's places lie about 59 px north of these things in this drawing (the discs are at 894,960 and 894,1088). I took the things it describes, not the px.

Nothing else in the drawing changed.

## Unsure

- I cannot see the drawings of 14/1 and 14/3 from here, only their halls. The shapes follow the data and the remark's words; whether they match those two drawings line for line is for the reviewer to compare.
- Whether anybody can get from the landing into the side spaces. If not, their outer lines should be paler (F-03), on 14/1 too.
- Whether the honeycomb gate at x 1433 to 1443 opens. If it never does, the map may have to end there.
- Natural or built lines: the stone is rough and drawn as natural, but the hall is very regular.

## Settled since the last run

- The two markers that looked misplaced now stand at 635,1024 and 1502,1024, both on drawn floor. That question is gone from the handoff.

## What the checks still report

- Three islands, all meant: the data has no zone line, so the check knows no exit, and the two side spaces are closed.
- Doors _0e5 and _0e6: half-yalm parts of the devices, no doorways.
- Two loose ends at the platform rails, free on purpose.
''')

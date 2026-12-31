import json
json.dump([{"id":"F004","reply":"fixed","text":"ledge-t329c1 ends at (888, 1102) now. In the preview that end is wide and round, like the same end at G-8. The opening to ledge-20 is still there: 6.0 px from end point to end point (6.1 before). The light between the two lines is about 1 px narrower than before, as the end is no longer thin; it is as wide as at G-8. svgq.py reach is OK on the new preview.","changed":["ledge-t329c1"]}],open("out/replies.json","w"),indent=1)
s=open("out/report.md").read()
i=s.index("## Round r0"); 
new="""# Meriphataud Mountains [S], regeneration run, round r0

## This round

- **cartographer:ledge-end-g9-ramp and F004, fixed:** the ledge on the west side of the ramp's opening at G-9 north (`ledge-t329c1`) ends at (888, 1102) in place of (888, 1101). In the preview the end is wide and round, as at G-8. The opening stays: 6.0 px between the end points, 6.1 before. The light between the lines is about 1 px narrower, as the end is no longer thin.
- Nothing else in the drawing changed, and the handoff holds as it was.
- Checked: the preview of the spot, of the same openings at G-8 and I-8, and of the whole map at normal size; `reach` is OK. The other places were not compared with the game's data again.
- `lint`, `doors` and `drops` still list places. The free ends at the ramps and the door reports are explained below and in the handoff. `drops` names 27 beside walked floor with no line, up to 7.1 yalms high; I did not go through them in this run.

The rest of this report is from the run of 2026-12-28.

"""
s=new+s[i:].replace("## Round r0","## First drawing (2026-12-28)",1)
open("out/report.md","w").write(s)

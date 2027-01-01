import json
p='out/handoff.json'
d=json.load(open(p))
d=[e for e in d if e['id']!='tone-flat']
for e in d:
    if e['id']=='mound-ledge':
        e['text']=("One open line, ledge-1, marks the mound of earth, round its outer foot, as on the zone's other maps. "
          "It ends in the open in the east on purpose, where the ground rises gently to the lower shelf. "
          "The upper bank inside it, about 2 yalm high, has no line on purpose: ticket-2026-12-31 asked to take it out (it was ledge-2, added for F002). Do not ask for it again.")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 68/4, regeneration run of 2026-12-31, round r0

- ticket-2026-12-31, done: ledge-2, the line of the mound's upper bank, is taken out. ledge-1, round the outer foot, is unchanged. This undoes the fix of F002 on purpose.
- Nothing else in the drawing changed.
- Handoff: the entry on the mound now tells of one line. The entry on the flat tone is gone, as the preview now darkens the south-east tunnel and the way to 68/5 (F004).

Unchanged from before: the traced walls drawn as natural walls; the five pillars; both exits to Wajaom Woodlands open and ending about where the game map fades them, with the tunnel beyond left out; the passage to 68/5 open, though the game map closes the chamber there.

The check for loose ends names the east end of ledge-1 at (1072, 1044). It is open on purpose: the ground rises gently there.

## Unsure

- The upper bank is about 2 yalm high, so by W-05 alone it could have a line. The remark ranks before that. I could not compare the zone's other maps myself, as this folder has only this map.
- The walkable floor runs over both banks of the mound without a break, so people may be able to walk up them.
- The small chamber's steps have no line. Most rise about 1 yalm or less, but the short east flank rises up to 2 yalm. The brief now calls the floor there out of reach (151 square yalms at (921, 1063)); I left it as plain floor, as the ticket does not ask about it.
- The marker map_from_a at (1046, 948) lies on the west wall of the north passage, not on its floor.
- The course of the north passage past the data's edge is judged by eye.
""")

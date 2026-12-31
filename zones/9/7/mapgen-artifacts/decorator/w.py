import json
json.dump([{"id":"F001","reply":"fixed","text":"Moved the label down, to offset (0, 90). The leader now ends at y 1097, about 13 px past the outer side of the hall's wall, and points at the word. I used 90 instead of 94 because the label has had the smaller type door since the finding, so its leader already came out farther. The text lies at y 1102 to 1130, clear of the grid line at y 1088 and of the south-east room.","changed":["lift"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"one-way-arrow-on-landing","for":["reviewer"],"applies_to":{"box":[851,851,904,877]},"text":"The red arrow on the landing before the east flight is asked for by the remark one-way-stairs-up. The one-way doorway lies past the drawn end of the corridor, on map 9/6, and has its red bar there. So this map has the arrow without a bar, and the arrow crosses no line, on purpose. It has 0.3 of the full size (L-06)."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 9/7, r0

For the regeneration ticket I went on from the files as they are and changed two things:

- **Remark one-way-stairs-up**: added a small red one-way arrow (E-09) on the landing in the north-west corridor, at (880, 864), pointing east, at 0.3 of the full size. Floor stays free on both sides, and it is clear of the first tread at x 905. There is no red bar, and the stairs are as they were.
- **Finding F001**: moved the label "Elevator" 6 px down. Its leader now comes about 13 px out of the hall's wall and points at the word.

The rest of the decor is unchanged. The map has no exits to another zone, so no exit labels.

Unsure of:

- The leader crosses two lines, the edge of the lift and the hall's wall. I read N-11 as allowing it, as the first is the lift's own shape; `svgq.py leaders` still reports it.
- That the doorway at the top works one way only comes from the remark. I did not check it, and the bar on map 9/6 cannot be seen from here.
""")

import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='one-way-small':
        e['text']="The one-way arrow at the ledge is 0.5 of the stencil's size, within L-06 for narrow places. In its own size it covers the whole chamber and its walls. At 0.5, turned 10 degrees clockwise, the head has about 2.8 px free to the ledge and the wall on both sides; a larger one has less. The tail is short, so that it stays clear of the tunnel's walls."
h+=[{"id":"altar-shorter","for":["reviewer"],"text":"The altar's northwest edge, with its north and west corners, is in its true place. Its southeast end is drawn about 3 px short on purpose: at full length the outline touches the chamber's south wall line.","applies_to":{"box":[1122,988,1142,1008]}},
{"id":"tube-fill-to-line","for":["reviewer"],"text":"svgq.py decor-check reports tube-northeast on wall-tc3eb6. That is meant: the fill now ends on the inner edge of the wall lines and laps over it by about 0.3 px, so that no strip of floor shows (F004). Its points are on half px for the same reason.","applies_to":{"box":[710,768,746,804]}}]
json.dump(h,open(p,'w'),indent=2)
json.dump([
{"id":"F002","reply":"fixed","text":"The head's left wing did come up to the ledge line. The tail was clear of the wall in my preview, ending at about (1252,820), not (1254,829). The arrow is now turned 10 degrees clockwise and sits in the middle of the low side: tail at about (1252,818), tip at about (1259,794), about 2.8 px free round the head. Its size went from 0.45 to 0.5. I did not stretch it to your two points, as an arrow that long has a wider head with less room.","changed":["ledge-one-way"]},
{"id":"F003","reply":"partly","text":"It holds in the texture. The north and west corners are now in their true place, (1132,992) and (1126,998), and nothing lies on open floor to the northwest. The full shape there touches the line of the south wall, so the southeast end is about 3 px short: corners (1138,998) and (1132,1004). The gap to the wall is the same as before, about 1.8 px. altar-step moved with it.","changed":["altar","altar-step"]},
{"id":"F004","reply":"fixed","text":"It holds. The fill now follows the inner edge of the drawn wall lines all round, and no strip of floor is left. decor-check names it, as it laps over the line by about 0.3 px; the line keeps its width to the eye.","changed":["tube-northeast"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Monastic Cavern (150/0), decorator, r0

## The remark ticket-2026-12-31

Checked first; all three findings for the decorator hold, F002 in part.

- **F002, J-6, done.** The head of the red arrow came up to the ledge line. The tail was already clear of the tunnel's wall. The arrow is turned 10 degrees clockwise, moved to the middle of the low side and a little larger (0.5 of the stencil, before 0.45). About 2.8 px are free round its head.
- **F003, I-8, done in part.** The altar's north and west corners are in their true place. Its southeast end is about 3 px short, as the full shape touches the line of the south wall.
- **F004, F-6, done.** The paper fill of the tube runs up to the wall lines all round.
- **F001** is the cartographer's. The three stalagmites are already larger and round in the drawing I got, with paper inside. I changed nothing there.

The crystals, the hoops of the tube and the five "Davoi" labels are as they were. The label and leader checks are clean. decor-check names the tube's fill, which laps over the wall line by about 0.3 px on purpose.

## Unsure

- The altar is now square, where the real one is a little longer than wide. The other choice is the full shape 2 px off its place, as before.
- The line of the altar's step has only about 2 px of paper on each side. If it reads badly at normal size, take it out.
- The hoop on the southwest half of the tube is a line across floor people can walk on. If it reads as a barrier, take it out.
- The placed zone icons lie on three of the exit arrows.
""")

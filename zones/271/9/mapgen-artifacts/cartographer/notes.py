import json
h=json.load(open("out/handoff.json"))
for e in h:
  if e["id"]=="shelf-ledge":
    e["text"]="A shelf of rock along the inner corner of the middle cave, 1.2 to 1.3 yalm over the floor, has no line on purpose (F002): the same shelf on maps 13 and 17 has none, nor does the game map, and it runs out into the floor at both ends. The drops check names it; that is known."
  if e["id"]=="left-out-steps": e["text"]=e["text"].replace("Without a line on purpose:","Also without a line on purpose:")
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The west end is gone, with the rest of ledge-1: F002 asks for the whole line to go, so there is no shortened line from (1039, 998) either.","changed":["ledge-1"]},
{"id":"F002","reply":"fixed","text":"ledge-1 is taken out, so the shelf has no line, as you say of maps 13 and 17. The cave wall west of it is as it was. The handoff says the missing line is meant.","changed":["ledge-1"]}],open("out/replies.json","w"),indent=1)
open("out/report.md","w").write("""# Cirdas Caverns [U], map 271/9, round r1

- **F001, F002:** `ledge-1`, the line on the rock shelf in the middle cave, is taken out. F001 asked for a shorter line and F002 for none, so that maps 9, 13 and 17 match. F002 covers both. Nothing else in the drawing changed.

As before, from round r0:

- **Drawn:** the cave on one level, with natural walls after the two traced lines, and the four passages with a short way beyond each.
- **Moved or cut:** the traced lines crossed the west mouth (to 271/8) and the east mouth (to 271/4). Both are cut open. The east way beyond is drawn straight, as on the game map, though the real tunnel opens into a cave there.
- **Left out on purpose:** the shelf, two rock steps of 1.2 yalm that lie 2 to 4 px from the wall, and the earth mound at the north wall of the middle cave.
- **Game map:** it lies about 8 px east and 10 px south of the data, by eye. The drawing follows the data.

Unsure of:

- The shelf is 1.2 to 1.3 yalm high, just over the 1 yalm people can climb, so the rule for drops (W-05) would give it a line. One drawing on all three maps (Z-01) goes before that here.
- Whether people can walk up the mound at (1049, 976). The data says so; I judged it from pictures only.
""")

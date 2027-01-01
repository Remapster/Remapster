import json
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="west-hall-no-arrows":
        e["text"]="The two side ledges of the west hall are drops without a red arrow, on purpose: the ramp in the same hall leads back up (E-09). Small arrows would not fit there either: the floor above the edge is 7 to 15 px deep and the tail needs about 28 px (F003)."
h=[e for e in h if e["id"]!="arrow-stays"]
h.append({"id":"arrow-stays","for":["reviewer"],"text":"The one-way arrow of the north-east hall stays at (1126,830), as the remark corner-ledge-on-the-drop says. ledge-t92829 now runs at x 1118, so the line passes behind the barbs of the arrow's head and no longer through its tail. The tail is on the high floor and the tip on the low one. The hall has no ramp or stairs between its two heights, so the exception of E-09 for halls does not apply.","applies_to":{"box":[1080,808,1150,852]}})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
open("out/report.md","w").write("""# Decorator's report, 275/3 (Outer Ra'Kaznar [U1]), r0 of the run for the ticket on I-6

**The ticket (remark corner-ledge-on-the-drop).** The ledge is the cartographer's, and the drawing I was given already has it on the drop: (1046, 797) to (1118, 797) to (1118, 870). The height map agrees: along y 830 the floor falls from 183.0 to 179.9 yalms at x 1119, and along x 1084 at y 797.

**Decor and labels: unchanged.**

- The red arrow stays at (1126, 830), as the remark says. In the preview it still crosses the ledge, with its tail on the high floor and its tip on the low one, clear of the walls.
- The west hall keeps its two side ledges without arrows. The ramp in the same hall leads back up, which E-09 now names as a reason for none.
- The game map shows no landmark, water or gold building and no name but the title, which compose adds. There are no exits to other zones, and passages get no label (E-04). The climbs are smooth slopes, so no stairs.

There were no findings and no feedback for me.

Unsure of:

1. With the line 8 px further west, it passes behind the barbs of the arrow's head and not through its tail. It reads well, but the arrow would sit more evenly with its anchor on the line, at (1118, 830). I left it, as the remark is clear.
2. The drop has not been tested in the game; the heights allow it.
3. The floor's tone still changes at a hard edge along some climbing corridors, clearest near (668, 1176) and (739, 1248). It seems to come from compose.
""")

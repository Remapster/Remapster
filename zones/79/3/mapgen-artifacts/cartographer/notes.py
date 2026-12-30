import json
p='out/handoff.json'
h=json.load(open(p,encoding='utf-8'))
d={e['id']:e for e in h}
d['floor-edge']['text']="The outer edge of the two squares is drawn uneven along the limit of the walkable data. No bank stands there; the game map closes its floor with a line too, up to 15 px further in. The larger floor is on purpose. The south-east corner of the north square is different: there the floor ends at a bank (join-bank-h7)."
d['basin-ledges']['applies_to']['box']=[1012,990,1052,1050]
d['basin-ledges']['text']="The short lines inside the south square are ledges of about 2 yalms at the rim of its hollow. They end open where the slope can be walked. The game map does not draw them inside the floor."
d['coast-to-frame']['text']="wall-117, 118, 123, 129, 138, 139, 140 and 141 run to the frame themselves (F005), and the decorator's 16 end pieces are gone (F007): keep it so. The edge of water.sea follows the walls to their ends: right frame, x 1984, at y 764, 861, 892, 922, 1092, 1240, 1432, 1606, 1762, 1874, 1894, 1957; lower frame, y 1982, at x 1192, 1218, 1690, 1726. compose thins the last 28 px of each line."
h.append({"id":"north-basin-bank","for":["decorator","reviewer"],"applies_to":{"box":[1042,916,1092,964]},
"text":"Remark join-bank-h7: ledge-td77fc now runs as one line from 1045,959 to 1086,921, and ledge-t280e8 is part of it. The floor ends there; the strip behind it is bare paper on purpose, though the walkable data has it as floor. The bank is about 2 yalms high and closed all along."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p,encoding='utf-8').read()
s=s.replace("# Caedarva Mire, map 79/3: cartographer, r2\n","""# Caedarva Mire, map 79/3: cartographer, regeneration run of 2026-12-30, r0

## This run
- join-bank-h7, done: ledge-td77fc and ledge-t280e8 are one line now, through the points the remark gives, under the id ledge-td77fc. The floor ends at it. The strip behind it and the piece of wall-3 round the strip are gone; wall-3 starts at 1086,921. Heights measured across the bank at six places show a step of about 2 yalms at each, so no way up was closed.
- The ticket's reason (scrub as bush, the signal tower) concerns no wall or floor: nothing changed for it.
- Nothing else in the drawing was changed. The handoff is brought up to date.

The rest of this report is from the run of 2026-12-28. It still holds, except that the floor behind the bank in H-7 is gone.

# Run of 2026-12-28

""",1).replace("## Round r2\n","## Round r2\n",1)
open(p,'w',encoding='utf-8').write(s)

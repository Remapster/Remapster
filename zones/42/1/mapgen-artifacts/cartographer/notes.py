import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='west-way-open':
        e['text']="To decide: the west way is left open and fading, as in the original. In this zone a shut wooden gate stands across its mouth, from about (942, 1097) to (951, 1106), and the game map draws a line there. The brief lists no exit or passage here, and the walkable floor ends in black at about (889, 1157). The table has neither the gate nor a gone exit, and the original's data is not in this folder, so nothing was changed. If the original's gate opens or its exit is gone here, the way is closed in this zone: a wall from (939, 1094) to (954, 1108) would show it."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';t=open(p).read()
i=t.index('- **West way');j=t.index('- The shops')
t=t[:i]+"- **West way, G-9:** left open, as in the original. A shut gate stands across its mouth here, the game map draws a line there, and the brief lists no exit. The table does not name it as a change, and the original's data is not in the folder to compare. If it is closed only in this zone, it needs a wall from (939, 1094) to (954, 1108).\n"+t[j:]
open(p,'w').write(t)

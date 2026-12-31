import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']not in('green-hollows','green-hollows-south','plank-stage')]
for e in h:
    if e['id']=='south-chamber-walkway': e['text']=e['text'].replace("the hollows' rims","the pits' rims")
B=["decorator","reviewer"]
h+=[{"id":"pit-h7","for":B,"applies_to":{"box":[1022,886,1078,972]},"text":"F007: the deep hollow at the east wall of the central caves is a dry pit, ledge-t68c4f with data-pit. compose fills it brown: no green or water here. The game map tints more ground than the pit. The gravel shelf west and north of it, about x 1026 to 1055, is now floor: the unseen wall runs along its inner rim, at the height of the shelf. The walkable data leaves the shelf out only where it carries the water flag, as with the other dark gravel. That people can stand there is read from the data, not tried in the game. The low bank down to the shelf has no ledge, like the other gravel dips; its height could not be measured."},
{"id":"pits-south","for":B,"applies_to":{"box":[1226,1508,1334,1620]},"text":"F007: the two hollows beside the raised walkway are dry pits, ledge-t25a07 and ledge-t295ee with data-pit. compose fills them brown: no green or water here. Each is one closed line, so the walkway's edge along a pit is part of the pit's line; ledge-t5b001, ledge-1, ledge-52 and ledge-53 are the rest of the walkway's edges."},
{"id":"plank-stage","for":B,"applies_to":{"box":[370,644,420,660]},"text":"F009: the plank stage at the north end, about 1.5 yalm high with a rope ramp, has no line on purpose (W-05). Map 176/3 shows the same chamber, so if it has a line there, it should go too; this folder does not show that drawing."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F007","reply":"fixed","text":"All three hollows are now one closed line each with data-pit=\"1\" and no floor inside; the preview fills them brown. The two in the south chamber keep their outline, and the walkway stays floor with its edges. In H-7 the pit now begins at the inner rim and the gravel shelf is floor: the unseen wall runs along that rim at the shelf's own height (-10.9 to -9.3), the 3D view shows a low bank down to flat gravel, and the walkable data leaves the shelf out where it carries the water flag, as on the gravel drawn as floor elsewhere. This is read from the data, not tried in the game. The bank has no ledge, like the other gravel dips; I could not measure its height. wall-17 is now part of the pit's line.","changed":["ledge-t68c4f","ledge-t25a07","ledge-t295ee","ledge-t5b001","ledge-1","ledge-52","ledge-53","wall-17","wall-19","floor-1"]},
{"id":"F009","reply":"fixed","text":"ledge-41 and ledge-42 are taken out and the stage is plain laid floor. ledge-43 stays. Whether map 176/3 still has a line on the same stage I cannot see from here.","changed":["ledge-41","ledge-42"]}],open('out/replies.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read().rstrip()+'''

## Round r1 of this run

- **F007**, fixed: the three deep hollows are pits, each one closed line with `data-pit`. The two in the south chamber keep their outline. In H-7 the pit begins at the inner rim, and the gravel shelf west and north of it is now floor.
- Why the shelf is floor: the unseen wall runs along the inner rim at the shelf's height, and the walkable data leaves the shelf out where it carries the water flag, as with the other dark gravel.
- The walkway's edges were cut in pieces, because each pit needs a closed line of its own. No edge moved.
- **F009**, fixed: the line of the low plank stage is gone (`ledge-41`, `ledge-42`). `ledge-43` stays. This takes back F001, as the rule has changed since.
- This replaces the earlier note that the hollows were left open for water.

### Unsure
- Nobody has tried in the game whether people can stand on the H-7 shelf.
- The bank down to it has no ledge, like the other gravel dips. Its height could not be measured, as the height map has no data on the shelf.
- Map 176/3 may still have a line on the same plank stage.
'''
open('out/report.md','w').write(r)

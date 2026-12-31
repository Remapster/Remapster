import json
p='out/handoff.json'; h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='no-water':
        h[i]={"applies_to":e['applies_to'],"for":["reviewer","cartographer"],"id":"basins-are-ponds","meant":True,
        "text":"All 60 basins are filled with the pond colour, rm-f-pond (S-03), each in the exact shape of the cartographer's closed line, as remark hollows-with-water asks. The ids are pond-<group>-<number>. The cartographer's line is the edge, so there is no second, thin water edge. The game map and the 3D view show no water there; the floor data does. This takes back the older entry no-water."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F006","reply":"fixed","text":"The bends of the leader are now at 1112,1075 and 1171,1118. It passes 10.3 px from the middle of wall-346 and 12.2 px from wall-325. The dot, the name and the arrow are where they were.","changed":["exit.zone_line:z3m4"]}],open('out/replies.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, round r0

For the regeneration ticket about the basins (remark hollows-with-water, 2026-12-31).

- hollows-with-water: all 60 basins are now ponds, in the pond colour, each filled right up to the cartographer's line: 12 in each of the four side groups, 4 beside the shrine's bridge, 8 on the south island. The lines are unchanged, and no floor or decoration lies in a pond.
- F006, fixed: the shrine's leader now runs about midway between the forecourt (10.3 px) and the end of the ring (12.2 px). Dot, name and arrow are where they were.
- All other names, landmarks, stairs and decorations are unchanged. The labels check finds all 23 labels clear; the decor check finds nothing.

Unsure:
- The smallest ponds, at the ends of the terraces and on the south island, show only a few px of green between their wall lines. They are true to the drawn lines, but hard to see at normal size.
- The leaders check still notes that the shrine's leader ends on no drawn floor. It ends in the dome, a landmark without floor.
- Seven exits are arrows with an empty text, and the anchor of z3m4 is 80 px from its exit. Their links on the finished map need a check.
""")

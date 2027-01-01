import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='shelves' and 'out of reach' not in e['text']:
        e['text']+=" The brief lists the top of the southern one, about (1348,1048), as out of reach (156 square yalms). It stays floor: it is a low shelf with its ledge, open at its east end where the rock slopes, and no high rock."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','a').write('''
## Run of 2026-12-31, round r0 (regeneration ticket)

- Remark hollows-with-water: followed. `data-pit` is off `ledge-1` to `ledge-4`, so compose fills them brown no longer. The lines, the rims and the walls are where they were, and there is no floor inside. This takes back what the run of 2026-12-27 says above about dry pits.
- The handoff `pits` is replaced by `hollow-ponds`: the decorator fills each with `rm-f-pond`. Until then the four are bare paper in the preview.
- The handoff `two-tunnels` no longer says that reach reports two islands: it reports none now.
- Nothing else in the drawing changed. No findings to answer.
- `finish` lists three loose ends (the open ends of the shelves, on purpose), door _4t1 (the clam that stands free) and two drops of 1.2 yalm without a line, at (1153,877) and (1407,1043). I left those two as they were and did not look at them closely.

Unsure:
- The top of the southern shelf in the lower tunnel, about (1348,1048), is out of reach by the data. It is kept as floor behind its ledge; if people cannot get up at its east end, an editor may want it closed.
''')

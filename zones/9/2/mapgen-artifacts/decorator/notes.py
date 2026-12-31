import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='one-way-doorways-drawn']
h.append({"applies_to":{"box":[830,834,1218,1214]},"for":["reviewer"],"id":"one-way-doorways-drawn",
"text":"The 13 red bars and small red arrows are asked for by decorator:one-way-doorways, with exact sizes and places. In the rooms round (928, 992) and (1120, 1056) the tail of the arrow crosses the dashed outline of the lower room, which fades there (E-09). That outline runs 4 px inside the wall, so the arrow cannot avoid it. The doorways without a bar are open both ways."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
new='''# Decorator, map 9/2

## Run of 2026-12-31, round 0

- decorator:one-way-doorways: done. Each of the 13 doorways has a red bar, 3 by 7 px, in the gap of its wall line, and a small red arrow from it, the way people can go. Places, sizes and directions are those of the remark. In the preview the bars fill the gaps from edge to edge, and the heads stay clear of the two square holes.
- Nothing else was changed: stairs and labels are those of the last run. There was no open finding.

Unsure of:

- At (902, 992) and (1146, 1056) the tail of the arrow crosses the dashed outline of the lower room, which lies 4 px inside the wall. It reads well in the preview, and the remark gives the place, so it stays.
- The leader of Elevator still crosses more lines than N-11 allows (F001, accepted).
'''
open(p,'w').write(s.replace('# Decorator, map 9/2\n',new,1))

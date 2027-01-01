import json
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[-1]:l for l in d['labels']}
a=L['z36a']; a['leader']={"attach":"left","points":[[-21.4,-42]],"shape":"straight","start":"none"}
L['z362']['note']=("exits.json: the exit label compose generates (rid:z362>z3h1); gamemap: printed at (1220, 515); "
 "the arrow starts just outside the cliff, in line with the tunnel, as from the tunnel's end it would cross the cliff line")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/handoff.json'; h=json.load(open(p))
h+=[{"id":"middle-exit-leader-end","for":["reviewer","editor"],"applies_to":{"box":[990,998,1023,1040]},
"text":"F006 is still open. The leader of the middle Quicksand Caves (exit.zone_line:z36a) cannot end at 1022,1008 in labels.json: a leader always runs on to a point 8.4 px outside the box round all lines of the label, and 1022,1008 lies inside that box. With a bend there it goes on down across the court and the tunnel, or back to the left. It needs a leader in compose that may end at its last point, or that measures the first line alone. A line in decor.svg would look right, but the label would then have no leader of its own."},
{"id":"north-exit-arrow","for":["reviewer"],"applies_to":{"box":[1138,592,1160,690]},
"text":"The arrow of the north exit (exit.zone_line:z362) starts at 1149,677, just outside the cliff wall-2, and not at the end of the drawn tunnel at 1158,732. This is meant: the ticket asks for an arrow clear of the cliff line. The game map draws its arrow clear of the cliff too, about 50 px further east."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F006","reply":"refused","text":"The finding is right, but labels.json cannot hold this end, so nothing is changed. A leader always runs on to a point 8.4 px outside the box round all lines of the label, and 1022,1008 is inside that box. I tried it with a bend at 1022,1008 and every side to attach to: the line goes on down across the court and the tunnel, up through the name, or back to the left. An end higher up, level with the middle of the Q, runs further past the name and looks worse. Name, number and leader stay as they were. See middle-exit-leader-end in the handoff for what compose would need.","changed":[]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 114/0, regeneration run, round r0

Remark ticket-2026-12-31 asks for two small things. One is done, one is not.

## Changed
- I-5, the north exit to Western Altepa Desert: its arrow no longer crosses the cliff line. It now starts at 1149,677, just outside the cliff and in line with the tunnel, and points straight up. The name did not move.

## Not changed
- F006, H-8, the leader of the middle Quicksand Caves: it still ends at 991,998. The label format has no way to end it under the Q. A leader always runs on to the edge of the box round the whole label, and 1022,1008 is inside that box. With a bend there, the line goes on across the court and the tunnel. A higher end, beside the middle of the Q, looked worse.

Everything else is as it was.

## Unsure of
- The north arrow leaves a gap of about 55 px to the end of the dashed tunnel, with the cliff line between them. The game map has its arrow about 50 px further east. I tried that place too, but there the arrow stands apart from its tunnel.
- F006 could be drawn as a plain line in decor.svg. I did not do that: the label would then have no leader of its own, and the line would not move with it. Whether that is good enough is for the editors.

## From before
- The leader of the south Quicksand Caves is long, about 155 px, and starts at the corner of the tunnel's mouth.
- `svgq.py labels` and `svgq.py leaders` still report the middle Quicksand Caves. They measure one box round all its lines; the letters are clear.
- The small rocks near 1140 720 and the fallen stones at the middle court are left out: the game map does not show them.
''')

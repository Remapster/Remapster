import json
p='out/drawing.svg'; s=open(p).read()
a='L998,804 L986,804 Z"/>\n'; assert s.count(a)==1 and 'ledge-1"' not in s
s=s.replace(a,a+'<path id="ledge-1" data-layer="walls" class="rm-s-wall_built" d="M986,780 L998,780"/>\n')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-passage-open':
        e['text']="Corrected in r1. The corridor ends at y 780 at the foot of a wall about 6 yalm high (measured by eye in 3D), and the way beyond runs on above it. So a ledge (ledge-1) crosses the way on purpose, and the way's floor and sides go on past it and fade (E-02). People can come down here but not climb back: a one-way arrow (E-09) across the ledge, pointing north, would fit. The game map draws the end closed. The brief names 99/0 as the map beyond, the finding F002 names 99/4 for the drop; I could not settle which label is right."
        e['applies_to']={"box":[984,766,1000,806]}
    if e['id']=='idol-room-same':
        e['id']='idol-ledge'
        e['text']="Place 3 of the brief: a small stone pedestal stands on the raised round stand at (1120, 992). In r1 the ledge of the stand moved 4 px west, so that the pedestal is in its middle (F001). The original, 151/2, still has the old position."
h.append({"id":"southeast-way-dashed","for":["reviewer"],"text":"Of the five ways past the passages only the one to 99/5 has dashed sides. That is compose's own judgement and fits: the way goes out through an archway in the rock.","applies_to":{"box":[1152,1176,1190,1192]}})
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"All five floors past the passages are 36 px long now. In the preview compose lets the walls go on along each and fades them; at 99/5 it dashes them, which fits the archway there. At the north one a ledge (ledge-1) crosses the way at y 780: in 3D a wall about 6 yalm high stands there and the way goes on above it. My opening of r0 lacked that line.","changed":["floor-3","floor-4","floor-5","floor-6","floor-7","ledge-1"]},
{"id":"F001","reply":"fixed","text":"The ledge moved 4 px west: its east side is at x 1126, it is centred on (1120, 992) and still open to the west.","changed":["ledge-t4d7e6"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 99/2, round r1

## Findings
- F002, fixed: the five ways past the passages are 36 px long. In the preview their walls go on and fade.
- F001, fixed: the ledge of the idol's stand moved 4 px west.

## Corrected from r0
- North passage (H-6): in r0 I opened its end without a line. In 3D the corridor ends at y 780 at the foot of a wall about 6 yalm high, and the way beyond runs above it. A ledge now marks that drop, and the way goes on past it, fading.

## Still so from r0
- Two new platforms, at H-8 and G-9/H-9, are drawn (places 4 and 2 of the brief).
- Places 1, 5, 6, 7 and 8 have no lines: barricades, crossbows and the like, too small to draw. I viewed only some of them in 3D.
- `finish` still lists four drops at the round stands along the ring, which the original leaves out too, and two doors with no line at them (`_kr0`, `_2rn`), which need no change.

## Unsure
- Which map lies beyond the north drop: the brief says 99/0, F002 says 99/4.
- How people get from the two platforms to 99/1; they may be one-way drops.
- The original, 151/2, may need the same changes at the idol's stand and at the passages.
''')

import json
p='out/drawing.svg';t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
tower='M1050,978 L1062,978 L1070,986 L1070,998 L1062,1006 L1050,1006 L1042,998 L1042,986 Z'
sub('L1044,969 L1070,970 Z"/>\n<path id="ledge-t2655f"','L1044,969 L1070,970 Z %s"/>\n<path id="ledge-t2655f"'%tower)
sub('L1098,1008 L1098,996"/>','L1098,1008 L1098,997"/>')
sub('M1114,896 L1114,884','M1114,898 L1114,884'); sub('L1128,886 L1127,896 Z','L1128,886 L1127,898 Z')
open(p,'w').write(t)
R=['reviewer'];DR=['decorator','reviewer']
def e(i,f,text,box,**k): return dict(id=i,**{'for':f},text=text,applies_to={'box':box},**k)
H=[
e('upper-deck',DR,'Table row 2. A round deck at about 19.5 yalm stands over the pool, with a tower on it and a bridge to the east gallery. Three short spurs (north, west, south) end in the air. The octagon is the foot of the tower, not a hole or a room. The ground island below is dashed under the deck. The game map shows only a small round island and a faint way east; the deck and bridge are drawn from the 3D view.',[1016,952,1122,1032],meant=True),
e('deck-cut-away',['surveyor','reviewer'],'The gallery trim takes the deck and bridge away as not floor (gallery.ops[1], 19.1 to 21.7 yalm). The 3D view shows a deck joined to the gallery by the bridge, and the data says players reach it. The pictures there show what lies under the deck.',[1016,952,1100,1032]),
e('west-walkway',DR,'Table row 1. New walkway at 16 yalm from the gallery through the door _2rj to a chamber. Drawn as floor with walls, since the game lists no room there. The game map does not show it. The object _2rz stands inside the chamber and needs no opening.',[851,979,966,1005]),
e('west-low-way-closed',DR,'Table row 7. The low way west has no exit now: nothing lies beyond x 960 in the zone. Its floor ends there with a wall across. The way runs under the gallery, so its sides are dashed.',[960,922,980,935],meant=True),
e('bulges',R,'The rounded shapes along the gallery walls are solid rock bulges. New: one over the north way (row 5). Gone: at H-7 (995 to 1017, row 4), at the west walkway (row 1), and two on the east wall at I-8 (981 to 1003 and 1006 to 1028), which the table does not list. All seen in the 3D view and in the gallery picture.',[966,896,1146,1031]),
e('north-way',R,'The north way stays as in the original, because the game map draws it and the table does not call it gone. In the zone data nothing lies beyond y 896, and the brief lists no passage there. Please decide whether it is to be closed like the west one. The gallery above it is now shut by a bulge, so only the low way leads there.',[1112,856,1156,915],meant=True),
e('south-drain',DR,'The brief lists a passage to 99/0 here. It is the low arch where the water leaves the garden, and it ends after about 3 px with nothing beyond. The wall stays closed, as in the original.',[1046,1076,1066,1086]),
e('garden-below',R,'The garden lies about 16 yalm under the gallery and is reached by the low ways under it, dashed at the corners. The reach check calls it cut off because it does not follow those.',[966,922,1126,1082],meant=True),
e('small-changes',R,'Table row 3 (a lamp) and row 6 (spear barricades on the gallery edge) change no wall or floor, so nothing was redrawn there.',[924,920,1092,1064]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Castle Oztroja [S], 99/6, round r0

No feedback and no findings were open. The drawing is the original's (151/6), changed only where the game differs.

| table row | what I did |
|---|---|
| 1, G-8 | Drew the new walkway and chamber west of the gallery, and took out the bulge that stood at its mouth. |
| 2, H-8 | Drew the round upper deck, its tower foot, three spurs and the bridge to the east gallery. The ground island below is dashed. |
| 3, G-7 | Nothing: only a lamp changed. |
| 4, H-7 | Took out the westmost bulge on the north wall. |
| 5, I-7 | Added the new bulge over the north way. |
| 6, H-8 | Nothing: spear barricades, no wall or floor. |
| 7, G-7 | Closed the low way west at x 960, where the floor ends. |

Not in the table: two bulges on the east wall (I-8) are gone in this zone, so I took them out.

## Unsure

- **North way (I-7).** The game map draws it, so it stays open. The zone data has nothing beyond it, and the brief lists no passage there.
- **Upper deck.** The surveyor marked it as not floor, but the 3D view and the brief's note that players reach it say otherwise. The game map does not show it clearly.
- **Passage to 99/0 (H-8).** It is a drain arch with nothing behind it. I left the wall closed, as in the original.
- **Chamber in the west.** It lies behind a door, but the game lists no room, so it is floor with walls.
''')

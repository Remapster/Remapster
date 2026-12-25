import json
p='out/drawing.svg'; s=open(p).read()
for a,b in (('L716,672 L724,672"','L716,672 L722,672"'),('L718,683 L724,672"','L718,683 L721,679 L722,672"'),('L718,683 L724,672 L716,672','L718,683 L721,679 L722,672 L716,672')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('f6-tunnel-kept','d7-way-kept','i9-way-kept')]
R=["decorator","reviewer"]
for e in h:
    if e['id']=='f6-new-rocks': e['text']+=" The rock west of the mouth now has its line up to the mouth's west corner (F001); the mouth itself stays open."
def add(i,b,t,**k): h.append({"applies_to":{"box":b},"for":R,"id":i,"text":t,**k})
add('f6-tunnel-closed',[705,668,771,736],"Place 5, remark gone-exit-f6: the tunnel runs on to the end of its ground at about (719,672) and is closed there by a dashed line, as at K-6. It is a dead end, open only at its mouth in the south-east. No fade, no exit label. The game map does not show the tunnel.")
add('d7-way-closed',[444,808,547,874],"Place 4, remark gone-exit-d7: the way is now ordinary floor with walls, as far as its ground goes, to x 448, and closed there. Nothing in the models bars it earlier. The last 20 px are drawn 2 to 4 px wider than the ground, so that floor shows between the two lines. The game map stops at about x 460. No exit label.")
add('i9-way-closed',[1144,1100,1198,1218],"Place 7, remark gone-exit-i9: the way is now ordinary floor with walls, as far as its ground goes, to about (1158,1216), and closed there. The game map draws only its start, to about y 1155. The low fence under the gate at (1151,1105) has no line: the walkable data goes through it and the original has the same. No exit label.")
add('all-ways-closed',[447,653,1526,1230],"This map has no exits, so the whole main floor counts as an island in the reach report. That is right here.",meant=True)
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"wall-2 now goes on by (758,732) to (762,735), the end of wall-17, and the floor's edge runs along it. The mouth between wall-17 and wall-16 stays open.","changed":["wall-2","floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report: 40/0, Dynamis - Buburimu, r0

The map is an alternate of 118/0. This round closes the three ways the editor named and answers one finding. The rest is as it was.

| item | what I did |
|---|---|
| gone-exit-d7 | The way is ordinary floor with walls to the end of its ground at x 448, and closed there. |
| gone-exit-f6 | The tunnel runs to the end of its ground at about (719, 672), closed by a dashed line as at K-6. |
| gone-exit-i9 | The way is ordinary floor with walls to the end of its ground at about (1158, 1216), and closed there. |
| F001 | The rock's line now reaches the west corner of the tunnel mouth, with the floor's edge along it. The mouth stays open. |

Places 1, 2, 3, 6 and 8 keep their drawing from the last run.

## Unsure

- Where the player really stops: in the models and the walkable data nothing bars the three ways, so each is closed where its ground ends. A barrier that only the running game sets would not show in this data.
- All three are therefore longer than on the game map, which stops at about x 460 at D-7 and y 1155 at I-9, and shows no tunnel at F-6.
- I-9: a low fence stands under the gate at (1151, 1105), across the way. The walkable data goes through it and the original has no line there, so I drew none. If it stops players in the event, the way should end there.
- D-7: the last 20 px are drawn 2 to 4 px wider than the ground, so that floor shows between the lines.

## Checks

I looked at the composed map whole, and at the three places enlarged. `svgq finish` lists 29 loose ends, none at the changed places, and the same number as in the last run. It counts 26 islands: with no exits, every piece of floor is one. I did not work through the drops it lists, as the drawing outside the table is approved.
""")

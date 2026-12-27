import json
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('wall-shel')]
for e in h:
    if e['id']=='stream-bank': e['applies_to']={'box':[856,598,944,684]}
h.append({"id":"side-tunnel-end","for":["decorator","reviewer"],"text":"The line across the blind side tunnel is meant: a steep bank, about 2.4 yalm high at its lowest spot, with the tunnel's end above it.","applies_to":{"box":[1328,1418,1343,1452]},"meant":True})
h.append({"id":"mounds","for":["decorator","reviewer"],"text":"Five round mounds stand at the walls, in G-4, F-5, F-7, G-7 and G-9. Each has a ledge along its steep side that ends in the open, where the ground can be walked. People get up there, so these need no one-way arrow.","applies_to":{"box":[738,484,948,1194]}})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
r=[
{"id":"F005","reply":"fixed","text":"Each of the four mounds has a ledge along its steep edge, from the wall round to where the slope gets gentle: G-4 (ledge-9), F-7 (ledge-10), G-7 (ledge-11), G-9 (ledge-12). The first follows your line, the others the height map. A fifth mound of the same kind in F-5 had none either (from -5.5 at 805,635 to -8.4 at 810,635); it got ledge-13.","changed":["ledge-9","ledge-10","ledge-11","ledge-12","ledge-13"]},
{"id":"F001","reply":"fixed","text":"The ledge goes on along the shore over 882,674 to 903,680 and ends there on the shore line.","changed":["ledge-tf06ad"]},
{"id":"F002","reply":"fixed","text":"I drew the ledge from wall to wall at y 1423 to 1425. At x 1334 and 1338 the ground jumps by 2.6 to 2.8 yalm within one px. Only a strip about 1 yalm wide round x 1336 rises without such a jump, at about 50 degrees, which is the limit of the walkable data. In 3D it is a rock face. I could not test it in the game, so it is a judgement from the heights and the picture.","changed":["ledge-14"]},
{"id":"F006","reply":"fixed","text":"In all four places the wall now follows the foot of the bank and the floor behind it is gone. The lines at the foot are walls now: wall-t9922f, wall-tfa5e9, wall-tb0ebe, and wall-27 for the old ledge-7. The bank beside the fifth mound, in F-5, had its floor drawn up to the rock with no line; there the wall follows the foot too. I left the small shelf at the stream (ledge-8, G-6), which looks alike but was not named: tell me if it should go the same way.","changed":["floor-1","wall-t9922f","wall-tfa5e9","wall-tb0ebe","wall-27","wall-t26eea","wall-t7d1ef","wall-tcdb8d","wall-16","wall-tc6950","wall-td2173","wall-tde0f9","wall-t59243","wall-t1108c","wall-tbadca"]}]
json.dump(r,open('out/replies.json','w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep("# Report: cartographer, 153/3, r0\n\nThere was no feedback and there are no findings. This is the first drawing of the map.\n","""# Report: cartographer, 153/3, r1

## This round
- F005: ledges on the four mounds, and on a fifth in F-5 that has the same steep edge.
- F006: the wall follows the foot of the bank beside each mound, and the floor behind it is gone. The same in F-5.
- F001: the hillock's ledge goes on along the shore to (903, 680).
- F002: a ledge across the blind side tunnel at y 1423 to 1425.

The rest of this report covers the whole drawing.
""")
rep("- Ledges at four shelves along the chamber walls, at one shelf by the stream, and round the hillock in the stream.","- Ledges at five mounds along the chamber walls, at one shelf by the stream, round the hillock in the stream, and across the blind side tunnel.")
rep("- Whether the shelves along the walls should show at all. The game map does not draw them.","""- Whether people can climb the bank in the blind side tunnel. The walkable data runs over it in a strip about 1 yalm wide, at about 50 degrees; in 3D it is a rock face.
- Whether the small shelf at the stream (ledge-8) should become wall like the banks of F006.
- The rock bank at the west wall between y 726 and 800: its top, about 8 yalm over the floor, is still inside the wall line, as on the game map. No finding asks for a change there.""")
open('out/report.md','w').write(s)

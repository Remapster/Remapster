import json
f='out/drawing.svg'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('L662,635 L657,640 L651,641 L650,647 L638,657 L632,660 L624,675','L663,635 L660,641 L655,652 L642,660 L633,663 L624,675')
r('layer="walls" d="M1114,758 L1114,730 L1109,731','layer="walls" d="M1114,730 L1109,731')
r('layer="walls" d="M1190,758 L1190,730 L1218,733','layer="walls" d="M1190,730 L1218,733')
r('d="M1114,758 L1190,758"','d="M1114,730 L1114,758 L1190,758 L1190,730"')
r('L1190,1344 L1216,1344 L1221,1323','L1187,1341 L1194,1347 L1204,1350 L1213,1347 L1217,1340 L1221,1323')
open(f,'w').write(s)
json.dump([
{"id":"F005","reply":"fixed","text":"The garden wall's north-west corner is moved up to about 9 px south-east, so a strip of floor shows between it and the cliff all the way round. The cliff is unchanged, and so is the pinch near (731,716).","changed":["wall-t383f3"]},
{"id":"F006","reply":"fixed","text":"Both quay sides from y 730 to y 758 are now straight built lines, drawn in one piece with the bridge's north edge, so the corners meet. The natural lines wall-t0a018 and wall-17, which held these two pieces, now end at y 730. The river's bank lines already ended there and are unchanged.","changed":["wall-tb2575","wall-t0a018","wall-17"]},
{"id":"F009","reply":"fixed","text":"The cape now ends in a rounded tip that reaches y 1350, about 6 px below the grid line, a little more than asked so that the uneven line stays clear of the grid.","changed":["wall-27"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='consulate-garden': x['text']+=" Its north-west corner is drawn a few px further in than the data, to keep the narrow way beside the cliff visible."
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read()
open('out/notes.md','w').write(n+"""
## Round 2
- F005: garden wall corner moved in, the way behind the consulate shows.
- F006: quay sides above the river bridge are straight built lines.
- F009: the east cape has a rounded tip below the grid line.
""")

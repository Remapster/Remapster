import json
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='dead-end-south'][0]
e['for']=['decorator','reviewer']; e['meant']=True
e['text']="The tunnel south of the south hall ends for people at a barricade of overturned mine carts and crates: the wall line from (825,1401) to (838,1405). Behind it lies ground nobody reaches, with paler lines (data-unreached), closed at x 800 where the ground ends (tunnel-end-f11). It is no exit: no arrow, no name."
h.append({"id":"deck-wall-end","for":["decorator","reviewer"],"applies_to":{"box":[940,1126,968,1138]},"text":"The wall between the upper deck and the lower one ends free at (953,1132) on purpose: the rock gap between the decks ends there, and the way past it, x 953 to 966, is open."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F007","reply":"fixed","text":"A natural wall line crosses the tunnel at the near side of the barricade, (825,1401) to (838,1405), and ends on wall-7 and wall-8. Both now stop there. The tunnel behind keeps its floor and its closed end at x 800, as one line with data-unreached (wall-145). dead-end-south in the handoff is rewritten and marked as meant.","changed":["wall-7","wall-8","wall-144","wall-145","floor-14"]},
{"id":"F008","reply":"fixed","text":"A built wall runs on from the corner of wall-82 at (944,1132) to (953,1132), along the gap in the height map. The way past it, x 953 to 966, stays open.","changed":["wall-146"]}],
open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
a=s.index('### Unsure'); b=s.index('## Round r1')
s=s[:a]+s[b:]
s=s.replace('## Regeneration of 2026-12-31, round r0','''## Regeneration of 2026-12-31, round r1

- **F007:** a wall line now crosses the tunnel south of the south hall at the barricade, (825,1401) to (838,1405) (`wall-144`). The tunnel behind it stays, closed at x 800 as tunnel-end-f11 asks, with paler lines, since nobody gets there (`wall-145`).
- **F008:** the wall between the two decks runs on to (953,1132) (`wall-146`). The way past it stays open.

`lint` now also names the free end at (953,1132), which is meant.

## Regeneration of 2026-12-31, round r0''',1)
open(p,'w').write(s)

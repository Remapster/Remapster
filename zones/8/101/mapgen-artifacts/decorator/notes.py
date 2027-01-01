import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='plants-stand-for-groups':
        e['text']="Each palm stencil stands for one of the five groups of giant plants, twelve plants in all; palm as decorator:ticket-2026-12-31 asks, to match 8/0 and 8/102. Each is moved some px so that its crown stays clear of walls, bones and the round rock; that at (1267,1142) is the farthest from its group, which hangs over the east wall."
h=[e for e in h if e['id'] not in('bones-rim','standing-bones')]
h+=[{"id":"bones-rim","for":["reviewer"],"text":"The rib cage of F001 lies on bare paper on purpose: it hangs on the rock face north of the arena. It is drawn about 10 px north of its true place, with shorter ribs, so that it stays clear of wall-1.","applies_to":{"box":[828,536,890,566]}},
{"id":"standing-bones","for":["reviewer"],"text":"The curved piece at (812,584) is not drawn. In the 3D view from (860,610), yaw 300, it is a few separate bones that stand upright at the foot of the cliff, with no spine. From above they make one short curve on the floor, which would read as a ledge.","applies_to":{"box":[800,568,824,594]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Drawn as bones-rim: a spine with five ribs in the style of bones-arena, on the bare paper north of the rim, moved up about 10 px and with shorter ribs so that none touches wall-1. The curved piece at (812,584) is left out: in 3D it is a few separate bones standing upright, and its one short curve would read as a ledge on the floor (handoff standing-bones).","changed":["bones-rim"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Boneyard Gully (8/101), decorator, r0 of the ticket run

## Remarks and findings
- `ticket-2026-12-31`: both parts done. The rib cage on the north rim is drawn (`bones-rim`), and the five giant plants in the southern hollows are palms now.
- `F001`: fixed with `bones-rim`. It stands about 10 px north of its true place, with shorter ribs, so that it keeps clear of the rim's wall. The curved piece at (812, 584) is left out: in 3D it is a few separate bones standing upright, and one short curve would read as a ledge.
- `wood-round-the-arena`: nothing to do, as in the last run. The rim is bare rock; only single trees cling to it.

## Unchanged
- The three skeletons on the ground, and the tree on the closed hillock.
- No water, no stairs, no labels: the data has no water, names no place and has no exit.

## Unsure
- 8/0 and 8/102 are not in this sandbox, so size and place of the palms and the shape of the rib cage were not compared with theirs.
- One palm stands for each group of plants, twelve plants in all. Each is moved a little to keep clear of walls, bones and the round rock.
- The rock arch over the arena is left out, as its lines would read as walls or a covered way. An editor may want it hinted at.
- Fainter bones are left out: at (900, 670), (992, 908) and (1248, 1148).
- The doors `_084` and `_085` are not marked. The data does not say whether they close in the game.
""")

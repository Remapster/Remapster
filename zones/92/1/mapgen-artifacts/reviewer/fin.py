import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The rim, the sunken ways, the six gates, the exit and the covered ways stand where the data and the game map have them. But every way between the levels is shut: the bank walls run across both ends of all eight footbridges and across four ramps, so six pieces of high ground look unreachable. Two small blemishes besides."
d['new'].append({"role":"decorator","cell":"F-9/d4","box":[706,744,1286,1363],"ids":["rock.basin-west","rock.basin-east","rock.pit","rock.north-court"],"severity":"low","category":"design","title":"Four rock stencils in a dungeon",
"text":"L-09 leaves stencils of the open land out of a dungeon, and a beastmen fort counts as one (T-01). The four rocks stand for pillars of about 6 to 10 px that the game map does not draw, and each stencil is two to three times as wide as its pillar, while three like pillars in the narrow ways have none. Right: these four go, and the basin floor stays plain. Also in: G-9, F-11, J-6."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 92/1, Beadeaux [S]

Two high findings and two low ones. The map goes back to the cartographer.

- All eight footbridges are closed at both ends by the bank walls.
- Four ramps between the sunken ways and the high ground are closed. No role mentioned them; the texture, the height map and the game map show them. I searched every bank wall in the height map for slopes of this kind and found these four.
- Low: the end of the north-east covered way runs into the wall beside it, and four rock stencils stand in a dungeon.

## Unsure

- The handoffs mark six islands as meant, and so `reach` reports OK. I judge that wrong: they are reached by the footbridges and ramps. After the repair `reach` should list none of them.
- The rock stencils: L-09 makes an exception only for trees that grow in the dungeon itself. An editor may want the same for real rocks.
- The game map tints the sunken ways green. I agree with the decorator that there is no water, so this is no finding. The levels differ only a little in tone; an editor may want more.
- The search looked at the height map only. A ramp hidden under a tree could be missed.
""")

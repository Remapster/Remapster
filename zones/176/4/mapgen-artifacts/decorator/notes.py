import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='one-way-drops':
        e['text']="Eight red arrows, one on each ledge: the seven crossings and the north end of the way to 176/5. The game map shows neither the ledges nor arrows. The data shows only that nobody walks up; that people can jump down is read from the shape of the slopes. The ninth arrow, in the tunnel in I-7, has its own entry (tunnel-steps-arrow)."
h=[e for e in h if e['id'] not in('tunnel-steps-arrow','low-mounds')]
h+=[{"id":"tunnel-steps-arrow","for":["reviewer"],"applies_to":{"box":[1126,834,1232,916]},"text":"The remark steps-arrow is done: the four stair lines are gone and one red arrow, drop-steps, crosses the easternmost ledge. It stands for all four ledges on purpose, so the other three have none. Scale 0.88: the visible arrow is about 45 px long, as the remark asks, and about 7 px of floor stay free on each side of its head."},
{"id":"low-mounds","for":["reviewer"],"applies_to":{"box":[920,940,1485,1440]},"text":"Please decide: the dungeon page now says that a low mound people can walk over has no outline (2026-12-30). The 13 mound circles (10 in the hall, 3 in the big chamber) are older and I left them, as no remark asks for a change. The floor data has walkable floor on top of every one, but as separate pieces, most of them with a gap to the floor round them. In the big chamber the tops are at -19.45 and the pebble bed at -20.0 to -20.9 yalm, so the rise is about 0.6 to 1.4 yalm, round the 1 yalm people can climb. The mounds in the hall carry jars and chests. If they count as low mounds, all 13 go."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 176/4, round r0 (regeneration ticket)

One remark, done. The rest of the decor is unchanged.

- **steps-arrow**: the four thin stair lines in the tunnel in I-7 are gone. One red one-way arrow (`drop-steps`) crosses the easternmost of the four new ledges, from about (1184, 888) to (1228, 894). It has 0.88 of the usual size, so it is about 45 px long, with about 7 px of floor free on each side of its head. It stands for all four steps.

## As before

- **Water**: one pool, in the south-west chamber, in the pond colour. The other patches in the data are dark pebble ground, and the game map shows floor there.
- **One-way drops**: a red arrow on each of the seven crossings and on the way to 176/5.
- **Mounds**: 13 plain circles, 10 in the hall and 3 in the big chamber. The game map shows none of them.
- **Labels**: none. The game map prints no names and the map has no exit to another zone.

## Unsure

- The mounds: a rule of 2026-12-30 says that a low mound people can walk over has no outline. These rise about 0.6 to 1.4 yalm in the big chamber, so the data does not settle whether people can. I left them and ask the reviewer (low-mounds in the handoff).
- The 3D view shows no water surface in the south-west pool; it follows the game map.
- That people can jump down at the seven crossings and at the way to 176/5 is read from the shape of the ground. Only the four steps in I-7 were tried in the game.
""")

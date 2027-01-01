import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('crystal-pointed-ends','crystals-half-opacity','crystals-cover-wall-ends')]
for e in h:
    if e['id']=='boulders-bare-paper':
        e['text']="The four boulders in the halls have no fill, by ticket-2026-12-31 and F-05: bare paper inside the cartographer's outlines. The game map leaves the boulders out. The outline of the one at 1004,1036 ends on wall-17, under the links of chain-west-hall."
h[:0]=[{"id":"crystal-chains-drawn","for":["reviewer","cartographer"],"applies_to":{"box":[956,980,1376,1160]},
"text":"The two crystals in the halls are crystal chains, by the remark crystal-chains. chain-west-hall has the points of wall-17. chain-east-hall has those of wall-18, but runs on 3 px at its east end, to 1373,1135, so that the last link covers the round end of the wall. If either wall moves, the chain has to move with it."},
{"id":"north-chains-pale","for":["reviewer","cartographer"],"applies_to":{"box":[456,836,802,884]},
"text":"chain-north-west and chain-north-east are at half opacity on purpose: they stand on high ground nobody reaches, like the cliff lines they join. They pass over the four points where wall-5 to wall-9 meet, and those pale lines show a little through the pale end links. Both follow the middle of the ridge in the full texture map, with the sag at 507,868 and 736,855. The ends are those of the remark crystal-chains: farther out, toward x 441 and x 567, that picture shows rock and snow over the north-west ridge."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"The four filled shapes are gone. Each ridge is one open line on decorations, rm-s-detail with data-chain=\"crystal-chain\": chain-west-hall on the points of wall-17, chain-east-hall on those of wall-18 and 3 px on at the east end to cover the wall's round end, chain-north-west and chain-north-east at half opacity. The north ones follow the middle of the ridge in the full texture map, with the sag at 507,868 and 736,855, and pass over the points where wall-5 to wall-9 meet. I kept the remark's ends for the north-west one (457,870 and 550,849): in the full texture map the ridge is under rock and snow beyond them. In the preview no gap shows at any wall end.","changed":["crystal-west-hall","crystal-east-hall","crystal-north-west","crystal-north-east","chain-west-hall","chain-east-hall","chain-north-west","chain-north-east"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report of the decorator, 127/0, round r1

A run for a regeneration ticket. In r0 the four rock fills went; in r1 the four crystals became chains.

- **crystal-chains** (**F007**): done. The four filled shapes are gone, and each ridge is a crystal chain on one open line.
  - West hall: on the cartographer's wall-17, point for point.
  - East hall: on wall-18, and 3 px on at the east end, so that the last link covers the wall's round end.
  - North: both follow the middle of the ridge in the texture map and pass over the points where the cliff lines wall-5 to wall-9 meet. They are at half opacity, as nobody gets there.
  - No gap shows at the walls, the floor or the boulder at 1004,1036.
  - The three notes on the old shapes are out of the handoff; crystal-chains-drawn and north-chains-pale take their place.
- **ticket-2026-12-31**, boulders (F004): done in r0 and settled. Bare paper inside the four outlines.
- **ticket-2026-12-31**, trunk (F005): the cartographer's, done as wall-16.

The exit label "Qufim Island" and its arrow are unchanged. decor-check and the label and leader checks are clean.

Unsure of:
- The links are narrower than the crystals in the texture map, the large ones about 11 to 14 px against about 20, as compose sets their size.
- In the north the pale cliff lines show a little through the pale end links.
- The north-west ridge may go on under the rock, to about x 441 and x 567. The chain stops where the remark says.
''')

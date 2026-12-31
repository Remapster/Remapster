import json
P='out/drawing.svg'; s=open(P).read()
H=json.load(open('out/handoff.json')); by={h['id']:h for h in H}
dr=['decorator','reviewer']
by['terrace-ledges']['text']="By cartographer:terrace-cliffs-unbroken, the 19 terrace cliffs are whole lines from end to end. The old pieces keep their ids and shape; ledge-300 to ledge-360 fill the gaps and share their end points. A line that ends in the open ends where the cliff runs out into a slope: people go up there. The game map does not draw these cliffs."
by['crystals-and-craters']['id']='craters'
by['crystals-and-craters']['text']="Not drawn: the round craters the game map shows as small circles: (1267,724), (1292,716), (1362,716), (1260,755), (1356,813), (1388,851). They are shallow and can be walked through. The road and fallen logs are not drawn either."
H+=[
{"id":"crystal-ridge-walls","for":dr,"text":"The walls of cartographer:crystal-chain-walls. compose takes only ids of a kind and a number, so chain-wall-1, chain-wall-2 and chain-wall-3 are the ids of the groups, and the walls in them are wall-300 (854,834 to 940,925), wall-301 (962,955 to 975,977) and wall-302 (1101,1132 to 1155,1291). The decorator lays the chain of crystals over them. The gap between the first and the second is a way: keep it clear. Terrace cliffs end on these walls at (909,885), (975,977), (1112,1166) and (1143,1230).","applies_to":{"box":[838,818,1172,1308]}},
{"id":"shelf-garlaige","for":dr,"meant":True,"applies_to":{"feature":"z3c8"},"text":"The shelf from I-9 to K-10 before the eastern way to Garlaige Citadel has cliffs all round, as cartographer:terrace-cliffs-unbroken wants. People reach it only through the Citadel and can drop from it to the field, 6 to 8 yalms, with no way back up. For the decorator: one red arrow (E-09) out over its north or east edge would show that; the data has such drops along y 1166, x 1170 to 1328."},
{"id":"pocket-i9","for":dr,"meant":True,"applies_to":{"box":[1103,1165,1144,1233]},"text":"A narrow pocket between the cliff at x 1104 and the south crystal ridge. No way leads in on foot: people drop in from the terrace west of it, 8 yalms, and drop out over its north edge at (1108,1166), 6 yalms. So it is floor. For the decorator: these are one-way drops (E-09), if arrows fit there."},
{"id":"terrace-i10-unreached","for":["decorator","reviewer","editor"],"meant":True,"applies_to":{"box":[1142,1226,1206,1295]},"text":"The terrace east of the south crystal ridge, about 7 yalms above the shelf, is closed by the ridge, two cliffs and the south wall, and the data finds no way onto it. It stays floor, because cartographer:crystal-chain-walls says the ground lies on both sides of the ridge. By F-05 it could be bare paper instead: the editor decides."}]
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Sauromugue Champaign, 120/0, round r0 of the regeneration run

## Remarks
- **cartographer:terrace-cliffs-unbroken**: done. Each of the 19 cliffs is one unbroken line from end to end. The old pieces keep their ids and their shape. 61 new pieces, ledge-300 to ledge-360, fill the gaps and add the missing sides, such as the north sides in K-8, K-9 and L-8. All of them were compared with the cracks in the height map.
- **cartographer:crystal-chain-walls**: done, but for the ids. compose refuses `chain-wall-1` as the id of a wall, so that is the id of its group, and the walls are wall-300, wall-301 and wall-302. The gap between the first and the second ridge is open.

## Small departures from the remarks' points
- Cliff 1 runs on by 5 px to end on the first ridge, at (909,885). Its piece above the old wall in G-6 lies 1 px further north, as compose joined the two otherwise.
- Cliff 13 ends at the rock, at (1052,976), not inside it at (1058,975).
- Cliffs 15 and 16 are cut where they meet the south ridge and go on behind it.
- Where the remark's points and an old piece differ by a few px, the old piece stays.

## The ticket's reasons
- The exit names (#92) and the banner (#411) are the decorator's. Nothing in the drawing was changed for them.

## Closed off now, on purpose
- The shelf before the eastern way to Garlaige Citadel (exit z3c8): reached only through the Citadel, as the remark says.
- A pocket in I-9 between a cliff and the south ridge: people can drop in and out.
- The terrace in I-10 east of the south ridge: nobody gets onto it.

## Unsure
- Whether the terrace in I-10 should be floor or bare paper (F-05). It stays floor; the handoff asks the editor.
- From earlier runs, not looked at again: the coast's position, read by eye from the game map, and the width of the arches in the south rampart.

## Checks
- `lint` lists free ends: cliffs that run out into a slope, ridges, old walls, fort gates and the coast.
- `drops`, in the box of the terrace remark: the drops of 2 yalms and more still without a line are fort walks, wall tops, crystal and loose rocks or logs. No cliff is among them.
''')

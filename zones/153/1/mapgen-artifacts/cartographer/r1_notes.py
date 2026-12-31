import json
h=json.load(open('out/handoff.json',encoding='utf-8'))
h=[e for e in h if e['id']!='stream-crossing']
h.append({"id":"stream-crossing","for":["decorator","reviewer"],"text":"Since the chamber in F-4 is shut at its bars, people get between the north side of the west hall and the middle hall only through the shallow stream, about one yalm below the ground, and in the south hall through the other one. reachable.geojson has the ground on both sides as reached on foot. svgq.py reach calls the halls between the two streams an island, as the floor is left open for the water; that is meant. The edges of the streams should stay light, so that the ways do not look shut.","applies_to":{"box":[476,564,1060,1189]},"meant":True})
json.dump(h,open('out/handoff.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F003","reply":"fixed","text":"You are right: the four views show the bars from wall to wall at both mouths. wall-56 closes the west mouth from 716,500 to 716,526, and wall-57 the south one from 754,564 to 787,566. The walls between them, wall-12 and wall-54, have data-unreached. The ends outside the bars went to wall-7, wall-53, wall-55 and wall-14, which keep their full lines. The floor stays. The handoff roots is corrected, and chamber-bars is new. With the chamber shut, reach calls the halls between the two streams an island; the way there is through the shallow water, as the handoff stream-crossing says.","changed":["wall-56","wall-57","wall-7","wall-12","wall-14","wall-53","wall-54","wall-55"]},
{"id":"F004","reply":"fixed","text":"The scrap and the spike are gone. floor-1 now ends at the wall at 488,776, and the tunnel floor is a piece of its own, floor-9, whose edge runs from 501,781 to 535,780 across the mouth.","changed":["floor-1","floor-9"]}
],open('out/replies.json','w',encoding='utf-8'),indent=2)
open('out/report.md','w',encoding='utf-8').write('''# The Boyahda Tree, map 153/1: cartographer, round r1

A run for a regeneration ticket. The changed floor-5 is untouched, and the work of round r0 stays.

## Findings of this round
- **F003** (fixed): the chamber in F-4 is shut. Roots stand side by side across both of its mouths, so a wall line now runs across each: wall-56 in the west, wall-57 in the south. The walls of the chamber (wall-12, wall-54) are marked as a part nobody can reach; its floor stays. In the last run I took these roots for ones that hang over a level floor, which was wrong here.
- **F004** (fixed): the scraps of floor on the pool at the west tunnel mouth are gone. The floor of the tunnel is now a piece of its own, floor-9.

## From round r0
- **burrow-and-chamber-gap** (done): the west wall of the east chamber (wall-45) and its floor stand about 10 px from the end of the burrow (wall-46).
- **F002** (fixed): the floor's edge has the same points as the bank lines of both islands.
- A ledge across each of the two tunnels from map 153/2 where people only arrive (ledge-7, ledge-8). Both need a red one-way arrow from the decorator.

## Checks
- `svgq.py reach`: both exits reachable, floor at all three passages. It names four islands, all meant: the chamber behind the bars, the two tunnel floors below the ledges, and the halls between the two streams, which people reach through the shallow water.
- `svgq.py lint`: 11 loose ends, the free ends of platform lips and island banks.
- `measure.py drops`: 55 drops beside walked floor with no line. I did not look at each.

## Unsure
- That people can wade the two streams comes from the data on reached ground, not from a try in the game. It matters more now, as the chamber is no way round.
- The two drops in the tunnels are measured from the data, not tried in the game.
- Still open from the last run: whether the feet of the great trees should be outlined, and whether people can get up the rock banks that are left out.
''')

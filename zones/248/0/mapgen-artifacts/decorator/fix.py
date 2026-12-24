import json
p='out/decor.svg';s=open(p).read()
for a,b in [('M1102,874 L1140,874 L1140,897','M1102,875 L1138,875 L1138,897'),
 ('L1094,1190 L1087,1198 L1079,1203 L1067,1203 L1059,1198 L1054,1190 L1054,1146','L1094,1188 A20,16 0 0 1 1054,1188 L1054,1146'),
 ('L997,1190 L992,1198 L984,1203 L972,1203 L964,1198 L957,1190 Z','L997,1188 A20,16 0 0 1 957,1188 Z')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='inn.shepherds-muster':
        l['anchor']['map']=[1220,1104]; l['label']['offset']=[164,-110]; l['leader']['points']=[[110,-110]]
json.dump(d,open(p,'w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id'] in('leaders-cross-cliffs','west-water-left-out')]
h[0]['text']="The leaders of the two guilds cross both cliff lines and the terrace edge before they reach their house: these lie between each name and its house, and the game map draws its leaders across the same lines. The leaders report also counts the outlines of the rooms 480, 481, 482 and 484, which no longer show under the gold."
h=[{"id":"gold-houses","for":["cartographer","reviewer"],"text":"By gold-buildings and R-06 the inn, the Mayor's Residence and the two guild houses are gold shapes traced from the game map. They cover on purpose: the rooms 480, 481, 482 and 484 and their doors, the closed north wing of the inn (floor-13), the roofs and outside stairs of the guild houses, and the lower street under the round ends of the inn (west) and of the Mayor's Residence (south-east).","applies_to":{"box":[787,1042,1238,1221]}},
{"id":"guild-houses-one-shape","for":["reviewer"],"text":"The two guild houses and the bridge between them are one gold shape, as the game map fills them without a line between. The short lines across their north ends are inner lines of the game map, not stairs.","applies_to":{"box":[957,1095,1094,1204]}},
{"id":"small-shed-on-cliff","for":["reviewer"],"text":"The small shed in the west stands on the cliff line and covers a piece of it, as on the game map. The texture map shows it turned by 45 degrees and a little farther east; the game map's shape was taken, by gold-buildings.","applies_to":{"box":[824,1238,839,1255]}}]+h
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"inn-closed-wing is removed. The new remark gold-buildings changes the rest: the whole inn, both wings, is now one gold shape (inn) as on the game map, so floor-13 with its lighter outline lies under it and does not show. The wing now reads as the second half of the inn. The counter in the inn is removed too.","changed":["inn-closed-wing","inn-counter-back","inn-counter","inn"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Selbina, decorator, round r0

## Remark gold-buildings
Done. Every building the game map fills with gold is one gold shape, traced from the game map:
- the inn with both wings and its round west ends;
- the Mayor's Residence with its round end and the step in its south-west side;
- the two guild houses with the bridge between them, one shape, with the two short inner lines of the game map;
- the guard house, the Sea Travel Agency (two shapes before), the shed by the sheep pen (unchanged) and the small shed in the west.

Removed from inside them: the counters of the inn and of the Mayor's Residence, the paper fill of the inn's closed wing, and the outside stairs of the guild houses.

## Finding F001
Fixed: the paper fill is gone. The closed wing is now part of the gold inn, so its floor does not show.

## Also changed
- The lines of all stairs are 4 to 6 px apart, as F-08 asks; they were about 8. The stairs beside the inn stop at its round end.
- The leader of the Fishermen's Guild is steeper, so that it no longer runs along the stairs in the north-west. That of Shepherd's Muster ends farther inside the inn.

The sea, the boat, the palms and the places of the names are as they were.

## Unsure
- The guild houses could also be two shapes and a bridge. The game map has no line between them, so they are one.
- The small shed follows the game map, which has it square and on the cliff line; the texture map shows it turned and a little farther east.
- The leaders of the two guilds cross more lines than N-11 allows. The cliffs lie between the names and the houses, and the game map does the same.
- F002 and F003, the pale spots in the sea and the ends of the shore line, are for compose; nothing was changed for them here.
""")

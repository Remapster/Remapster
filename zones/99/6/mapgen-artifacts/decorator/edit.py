import json
p='out/decor.svg';s=open(p).read()
O='M1050,978 L1062,978 L1070,986 L1070,998 L1062,1006 L1050,1006 L1042,998 L1042,986 Z'
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('M1053,986 L1059,986 L1063,989 L1063,995 L1059,999 L1053,999 L1049,995 L1049,989 Z',O)
r('class="rm-f-rock" d="M1053.5,987.5 L1058.5,987.5 L1061.5,989.75 L1061.5,994.4 L1058.4,997.5 L1053.6,997.5 L1050.5,994.4 L1050.5,989.75 Z"','class="rm-f-paper" d="'+O+'"')
open(p,'w').write(s)
json.dump([
{"id":"tower-foot","for":["reviewer"],"text":"Table row 2. The octagon in the middle of the round deck is the foot of the new tower. It is filled with the paper colour, and the pond stops at it, so that it reads as a solid tower and not as a hole. The small tower fill of the original is gone. The game map shows only a round island here.","applies_to":{"box":[1042,978,1070,1006]}},
{"id":"west-chamber-plain","for":["reviewer"],"text":"Table row 1. The chamber has a dais under half a yalm high, about 14 px across, with a small object on it, and crystals hanging from above. They are left out as too small to help; the chamber stays plain floor. The game map does not show the chamber.","applies_to":{"box":[851,979,877,1005]}},
{"id":"no-labels","for":["reviewer"],"text":"The game map prints no name inside this map, and the zone has no exit here, so labels.json is empty on purpose.","applies_to":{"box":[840,860,1240,1120]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Castle Oztroja [S], map 99/6, round r0

No remarks and no findings were open.

## Changed

- Row 2, the tower over the pool: the drawing's octagon now has a solid fill in the paper colour, and the pond stops at its edge. Before, pond colour and the original's smaller tower showed inside it.

## Left as it was

- Pond, shore and the eight palms: the texture shows them where the original has them.
- Row 1, the west walkway and chamber: plain floor. A low dais with a small object is left out as too small.
- Rows 3 to 7: nothing for water, landmarks or decorations. The bridge has no lines across it in the texture, so it is a ramp and has no stairs.
- No labels: the game map prints no names here, and there are no exits.

## Unsure

- Whether the dais in the west chamber should be drawn.
- The game map shows a small round island with a faint way east, not the deck, its three spurs and the tower. The drawing follows the game's data.
''')

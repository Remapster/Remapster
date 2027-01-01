import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('neck-shade','hall-arrow')]
h.append({"id":"hall-arrow","for":["reviewer","cartographer","editor"],"applies_to":{"box":[967,979,1068,1082]},
"text":"The round drop in the hall (wall-41) has exactly one red arrow, hall-drop-arrow, at (1045,985), as W-11 asks for a round drop with ledges inside. This replaces 'no red arrow' in the cartographer's entry hall-shaft. The three square holes have none, as before. Still open for an editor: the data has an unseen plate at -0.8 yalm over the shaft. If a try in the game shows that it keeps people from dropping in, the shaft is a pit (W-12): the cartographer then changes wall-41, and the arrow goes."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","changed":["hall-drop-arrow"],
"text":"One small rm-one-way (size 0.45) now crosses wall-41 at (1045,985), turned 119 degrees towards the middle of the hall. The tail is on the ledge in front of the north passage, the head in the dark part, and floor is free on both sides. It stands there and not at (1056,991) because the corner of wall-37 is close behind that spot. The three square holes have no arrow. The unseen plate at -0.8 yalm is not settled by the data; I followed the ticket, which takes the shaft for a drop."}],
open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Map 9/3, round 0 of the regeneration for the red arrow in the round hall

No feedback for the decorator. One open finding, F003, which is also the reason of the ticket.

- F003, fixed: the round drop in the hall has one small red one-way arrow (hall-drop-arrow) across the inner edge of the ledge at (1045,985), pointing to the middle. W-11 asks for exactly one at a round drop with ledges inside. The ticket gave (1056,991) as an example; the arrow stands a little to the north-west, in front of the north passage, where its tail has more room.
- The three square holes have no arrow.
- Nothing else in decor.svg changed, and labels.json is as it was. The checks of labels, leaders and decor pass.
- Handoff: hall-arrow is new. neck-shade is gone, since the reviewer found that shade fixed (F002).

## Unsure

- The data has an unseen plate at -0.8 yalm over the shaft. If a try in the game shows that it keeps people from dropping in, the shaft is a pit (W-12) and the arrow has to go.
- 9/4, 9/13 and 9/15 may still say "Lift". Their drawings are not in this folder, so this was not checked.
''')

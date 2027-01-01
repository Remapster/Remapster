import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='lift-as-on-93-2':
        e['text']=("The lift has the building outline and no fill, so the cavern floor shows on its deck and ramps (ticket-2026-12-31, F004, E-10). "
          "This is on purpose: L-01 would put paper in it, but people walk on it. By the ticket, 93/1, 93/2 and 93/14 show the floor there too; "
          "their drawings cannot be seen from this folder, so please compare the outline with them (Z-01). The ticket says the label is right.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F004","reply":"fixed","text":"Agreed. I took the paper fill out, so the deck and both ramps show the cavern floor; shape and outline are the same. In the preview the deck measures #eac883, the colour of the open floor round it. I chose no fill over rm-f-floor_built because the ticket (ticket-2026-12-31) allows both and says 93/1, 93/2 and 93/14 show the floor (Z-01), and because the floor here is natural ground: laid floor (#f1daa4) is lighter than paper (#edd08e) and would still stand out as a block.","changed":["lift"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Ruhotz Silvermines, 93/10: decorator, r0 of the run for the ticket of 2026-12-31

- **ticket-2026-12-31 and F004, fixed:** the lift in H-7 to I-8 has no fill any more. Its deck and both ramps show the cavern floor, in the same colour as the floor round it. Shape and outline are as they were.
- **Why no fill, and not laid floor:** the ticket allows both and says 93/1, 93/2 and 93/14 show the floor. Laid floor is lighter than paper, so on this natural ground the deck would still stand out as a block.
- **Everything else as it was:** the label "Elevator", which the ticket calls right, and no water, stairs or other landmark. The game map shows none, and the map has no exits to other zones.
- **Checks:** the preview was looked at beside the game map, over the whole drawn area. The label, leader and decor checks found nothing.

## Unsure

- I cannot see 93/1, 93/2 and 93/14 from this folder. That they show the floor is taken from the ticket; the lift's outline should be compared with theirs. F021 of the zone review is not in this folder either.
- The dark patches where the tunnels fork may be puddles. No data marks them as water.
- The five open tunnel ends are F001, a question for the editors.
''')

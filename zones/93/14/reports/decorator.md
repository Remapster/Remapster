# Decorator, map 93/14 (Ruhotz Silvermines), r0 of the ticket run

## Remarks

- ticket-2026-12-31, done:
  - Lifts (F023 of the zone review): `lift-north` and `lift-south` are now `rm-s-building` on `landmarks`. Their shapes are unchanged.
  - Sheds (F024 of the zone review): `shed` and `shelter` are taken out. The floor runs on where they stood.

There were no open findings on this map.

## The map

- Water: none. Stairs: none; the south-east tunnel climbs about 24 yalms as a plain ramp.
- Landmarks: the two lift platforms with their ramps. The game map draws neither.
- Labels: the two "Elevator" only, type `door` (E-10), unchanged. The game map prints only the title, and there are no exits to other zones.

## Unsure

- Whether the lifts now look the same as on 93/1, 93/2, 93/10 and 93/18: those maps are not in this folder, so I followed the class and the drawing layer the ticket names.
- The platforms have no paper fill, because their decks are floor. If the other maps fill theirs, these need it too.
- In the preview the floor tone still has a faint upright edge across the south-east tunnel at about (1161, 1120). It is in neither SVG, so it seems to come from compose.

import json
p='out/drawing.svg'; s=open(p).read()
o='785,784 L798,780 L814,783 L819,789'; assert s.count(o)==2
open(p,'w').write(s.replace(o,'785,784 L792,781 L808,781 L815,783 L819,789'))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='bend-ledges':
        e['text']="The two short lines inside the bends are ledges: the bank along the outer side drops 1.2 to 2.2 yalm to the hollow there. The game map leaves them out. North of them the bank slopes down with no step over 1 yalm, so the lines end in the open on purpose."
h.append({"id":"chambers-natural","for":["decorator","reviewer"],"applies_to":{"box":[778,776,888,834]},"text":"The two north-west chambers have walls of laid stone but a floor of bare earth. The lines follow the ground (W-01), so walls and floor are natural here on purpose."})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Giddeus, map 145/15, round r0

There were no remarks and no open findings. The regeneration ticket asks for the style guide of today.

## This round

- **Styles.** The drawing carried the old colours and widths. It now has those of today: natural walls 3 px, natural floor in the darker ochre.
- **Walls and floors.** Checked against the walkable floor. The line now takes in floor it had cut off by 2 to 4 px: the north-east bend (1246, 921), the west bend (731, 991), the wall at (894, 856) and the corner at (953, 882). The central cave's north-east side and the west chamber's north wall follow the picture more closely.
- **Exits.** The map has no exit to another zone. The three passages to 145/1 stay open. The view of the whole zone shows the ways going on straight there, as drawn.
- **Holes and pits.** None on this map, so there is no mark. The dark spots in the chambers are pots, stone stumps and fire stands.
- **Labels** are the decorator's.

## Moved or left out on purpose

- The west chamber follows the outer edge of its floor. The traced line ran along the pots and crates.
- The sides of the central cave's passage run straight through the notch at y 996, where two cuts of the trim meet.
- Small nooks are left out, the deepest about 2 yalms, at (816, 987).
- Pots, crates and fire stands are not drawn. The rock at (931, 851) is plain floor.
- The rock slope at (906, 882) stays outside the wall. The data calls it walkable, but it lies some 5 yalms above the floor beside it.
- The short way north of the east chamber stays left out (F001).
- The listed passage to 145/0 at (877, 800) is closed: it lies on the canopy, 6 yalms above the floor.
- Traced lines are joined into one outer and one inner line.

## Checks

- Reach and doors are fine. The four loose ends that lint names are the ends of the two ledges, which end in the open.
- The drops without a line are pots, crates and stumps, the rock at (931, 851), and the feet of the walls.

## Unsure

- **The walls of the two chambers.** They are laid stone, but the ground is earth. The style guide goes by the ground, so they are natural walls.
- **The two ledges in the bends.** The drop is too high to walk up, so they have a line, but the game map has none. They are only 19 px long; how they look is F002, which is for compose.
""")

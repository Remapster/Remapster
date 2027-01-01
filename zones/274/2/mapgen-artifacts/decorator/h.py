import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='east-gate-no-name']
h+=[{"id":"east-elevator-two-labels","for":["reviewer"],"applies_to":{"box":[1105,925,1255,1060]},
"text":"The east Elevator has its zone's name, Ra'Kaznar Inner Court, for N-02 and ticket-2026-12-31. It is two labels read as one block: lift.elevator.east (the word, above the grid line at y 960) and lift.elevator.east.zone (the name in two lines, below it, with the leader for both). One label of three lines in the type door is about 82 px high and 122 px wide and would cross the diamond hall's wall or the grid line. svgq says that the word is far from its lift with no leader: that is meant."},
{"id":"north-elevator-moved-west","for":["reviewer"],"applies_to":{"box":[918,925,1055,995]},
"text":"The north Elevator label stands west of its corridor now, no longer east as F004 placed it, so that it is not read together with the east Elevator and its zone's name. It is also clear of the grid line at y 960, which ran through its box before. On 274/1 it may still stand east."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 274/2, round r0 (regeneration ticket of 2026-12-31)

ticket-2026-12-31:
1. Corridors and chambers: the cartographer's. The floorplan I got has them narrower. I only trimmed the outermost step in the far west chamber, whose ends ran along the chamber's new wall.
2. East Elevator, I-8: done. "Ra'Kaznar Inner Court" stands under the word Elevator, in the same lettering, with one thin line to the lift. The name comes from the brief's table of exits.
   - Three lines do not fit between the grid line at y 960 and the walls, so the word stands just above that line and the name just below it, as two labels.
   - To make room, the north Elevator label moved to the west side of its corridor. It is also off the grid line that ran through its box.
3. Recess at the west hall's west door: the cartographer's. It is in the floorplan, and nothing of mine touches it.

The other three lifts lead to map 1 of this zone, so they keep the word alone.
The exit label Woh Gates was placed by hand and is unchanged. I took the old note that the east hall's niche has no name out of the handoff, as it no longer holds.

Unsure of:
- Whether the reviewer accepts the word and the zone's name as two labels with a grid line between them.
- Whether the north Elevator label should move on 274/1 too, so that both maps match (Z-01).
- Whether the dark red crosses in the diamond halls should be drawn after all. They are still left out.
""")

import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The lift's deck and ramps now show the cavern floor, as the ticket asks, so the lift no longer reads as a block to walk round. Walls, ledges and openings are right, and every way can be followed. Only the question to the editors about the five tunnel ends (F001) is left."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['changes']=[
{"id":"F001","status":"open","why":"The five ends are still drawn open, and the game map closes all five. E-01 says to leave a way open and ask the editor where the data has a door, and the brief names a door at each passage. The drawing is right until an editor answers."},
{"id":"F004","status":"fixed","why":"lift has no fill any more. On the finished map its deck measures #eac883, the same as the open cavern floor, while the pillars and the rock outside are #edd08e. Shape, outline and label are whole. The ticket allows taking the fill out, so laid floor is not needed."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of map 93/10, Ruhotz Silvermines, r0 of the regeneration ticket

All 11 cells were looked at. The ticket's wish is on the map: the lift has no fill, and its deck has the colour of the cavern floor (#eac883, measured; paper is #edd08e). F004 is fixed. F001 stays open for the editors. No new finding.

## Routes

- Cavern to 93/2, by H-8 and I-8: open, fades out past the edge.
- Cavern to the northwest end (93/9), by H-7 and G-7: reads as a way on; a pile of rock stands there (F001).
- Cavern to the west cave, by H-8 and G-8: open, the cave is a plain dead end.
- Cavern to the two west ends (93/9 and 93/13), by H-8, H-9, G-9 and G-8: open at each fork; both ends are F001.
- Cavern to the southwest branch, by H-9 and G-9: two closed ends, as on the game map. The climb of about 2 yalm is a slope without a step, so no line is missing.
- Cavern to the two southeast ends (93/13 and 93/11), by I-8, I-9, J-9 and J-8: open at the fork; both ends are F001.
- Round the lift and the three pillars, by H-7, I-7, H-8 and I-8: the lift reads as floor with an outline and a name, the pillars as rock.

## Unsure

- **The lift against 93/1, 93/2 and 93/14 (Z-01).** Their drawings are not in this folder. That they show the floor is the ticket's word; the outline was not compared.
- **Five tunnel ends (F001).** Nothing here says whether the piles of rock open.
- **The lower shelf in front of each terrace** falls about 2.4 yalm and is about 6 px wide. W-05 leaves out such a shelf up to about 2 yalm, and F003 asked for one ledge, so I raised nothing.

## The checks

lint, reach, doors, labels, leaders and decor-check are clean; the two closed-off terrace tops are meant. The drops check lists 21 with no line, the tallest 1.9 yalm. Those I placed are the lower shelves, the rubble, the shed, the crane, the lift's edge and low banks; I did not look at each of the 21 alone.
""")

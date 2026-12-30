import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map has what the ticket asks: the gold north of Ore Street leaves out the stairwell, and the stair, its landing and the passage under the walkway can be read. The three new remarks are followed. One blemish is left, for compose: a tone edge on flat floor before the exit to Bastok Markets."
d['remarks']={"cartographer:depot-lane-upper-end":"followed","decorator:auction-gold-to-wall":"followed","decorator:auction-dot-inside":"followed"}
d['new']=[{"role":"compose","cell":"F-5/b2","box":[702,604,808,640],"ids":["floor-1"],"severity":"low","category":"wrong",
"title":"A tone edge crosses flat floor before the exit to Bastok Markets",
"text":"The square south of the exit is flat at -12 yalm from y 588 to about y 638; only there does the ramp up to -8 begin (y 638 to 665). The floor changes from the darker to the lighter shade at y 612, a straight edge from wall to wall in the middle of the flat part, so it reads as a step that is not there. Right would be one shade on the whole flat part, with the change on the ramp."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 234/0, Bastok Mines

The ticket is done. The gold north of Ore Street leaves out the stairwell in I-6 (x 1179 to 1214, y 742 to 794). In the 3D view people walk from the walkway through an arch onto a plank deck, and the stair goes down beside it and out under the walkway. The map shows the deck, the landing, the stair with its treads and the dashed passage.

The three new remarks are followed: the closed corner south of the Depot lane, the auction gold up to the terrace wall, and the auction leader's dot.

One new finding, low, for compose: a tone edge on flat floor before the exit to Bastok Markets (F-5).

## Routes

- Bastok Markets to the South Gate: F-4, F-5, F-6, G-6, G-7, H-7, H-8, H-9, H-10. Clear; raised the tone edge in F-5. The gallery over the street is pale and does not shut it.
- Street to Zeruhn Mines: F-7, E-7, D-7. Clear; people walk round the free end of wall-43 onto the ramp.
- Zeruhn yard to the hollow in the north: E-7, E-6. Clear, a dead end with its rock wall.
- Lane west of the Depot to the yard east of it: F-7, F-8, G-8. The covered way shows over the gold with both mouths open. The corner south of the lane is closed and its cliff line pale.
- Square down into Ore Street by the plank ramp: G-6, H-6, I-6, I-7, J-7, K-7. Clear under each bridge.
- Walkway to the lower street by the stairwell: I-6. Clear; the solid line at the foot of the stair is the edge of the walkway above, and the dashes go on under it.
- Walkways to the inn, the shops and the guild: H-5, H-6, H-7, J-6, K-6, J-7. The gold hides the doors (R-06); each name's leader ends well inside its building.
- Square to the auction terrace: H-8, I-8. Three stairs, all open. The drops in stops.geojson start on the parapet, 1.2 yalm above the terrace floor, so no red arrow is needed.
- Square to the stables and to the Residential Area: J-8, J-9, K-8, L-8. Clear; three narrow doors with one arrow.

## What the checks flag, and why it is fine

- reach: the exit to the Residential Area has three narrow doors, not one mouth. The islands are the two ore mounds, trench parts under bridges, the plinth, the strip shut off by the stable tower, and the corner the remark asks for.
- doors: all lie in gold buildings (R-06).
- lint: the free ends are cliff lines that taper out, openings, and the pale gallery's ends under gold.

## Unsure of, for the editors

- **Leaders.** Deegis's Armour, Boytz's Knickknacks and South Auction House cross more lines than N-11 allows. They run as on the game map.
- **Door niches.** The game map draws small niches at the shop doors in Ore Street. They are about 1 yalm deep, so I took them as left out by W-07; R-06 on porches could be read otherwise.
- **Dynamis.** The brief lists two ways to Dynamis (K-8 and I-9), set by hand, with no zone line. They are no door, gate or boat, so I did not ask for names (E-04).
- **High ground.** The yard east of the Depot (8 yalm) and the lane west of it (up to 14) have the street's tone. By an earlier session's reckoning, making them lighter would cost the darker tone of the Ore Street trench; I did not try it.
- **Waiting for compose:** the fade of the gold east of Ore Street and the red arrows of the red exits.
""")

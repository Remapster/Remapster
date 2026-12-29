import json
D=["decorator","reviewer"];R=["reviewer"]
def e(i,f,t,b,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
h=[
e("loft-shelf",D,"Row 1. New upper floor (floor-L1) in the middle chamber: the north-east tunnel climbs to a rock shelf at 41 yalm, over the chamber floor at 32. From the shelf people walk west onto the plank loft (40), over a plank onto the wine press (39.8), and down a plank ramp to the chamber floor. The round bump at (1221, 1112) is the top of the wine press: a landmark there would explain it. The faint dashed line under the shelf is the rock wall of the chamber below it.",[1200,1084,1246,1128]),
e("ramp-wider",D,"The ramp is about 3 px wide in the data. Its sides are drawn about 7 px apart on purpose, or the two lines would leave no floor between them. It is a plain ramp, not stairs, and is open at the foot, near (1240, 1124).",[1230,1105,1246,1128]),
e("ramp-pocket",R,"The wall east of the ramp was moved out to the data's edge: there is walked floor in this small bay, which the original leaves out, and the ramp now stands beside it.",[1238,1103,1254,1119]),
e("boulders-gone-drawing",D,"The five closed outlines of the original's boulders are taken out, floor filled in: two in the west chamber, one each in the north, middle and south-east chambers. Row 3 lists one of them.",[796,892,1378,1284]),
e("chamber-decks",D,"Rows 2, 3 and 4. The straight lines in the west, north and south-east chambers are the edges of wooden decks 1.3 to 2.4 yalm high. The opening in each is its ramp. The game map does not draw them; W-05 asks for the line. The barrel racks and shed fronts behind them are furniture and are not drawn.",[830,930,1346,1284]),
e("low-decks",R,"Rows 1, 5, 6, 8, 9, 10 and the niche of row 7: new low wooden decks, left as plain floor. Most of their edges are steps of about 1 yalm. Short pieces of 1.3 to 1.9 yalm have no line: the deck in the middle chamber, most of it hidden under the loft and the press, the deck of the north-west chamber (794, 957), and the one at (1505, 1027). The parts of the decks that run on into the rock are no floor.",[766,924,1522,1180]),
e("crossing-bend",R,"Row 7. The rock is another shape here: the way south of the crossing bends south-west sooner and its outer corner lies at (1369, 1102). Drawn after the data, up to about 11 px from the original's line and from the game map. The niche north of the crossing fits the data as it was.",[1360,1030,1392,1104]),
e("small-things",R,"Rows 11, 12 and 13 are posts, sacks and other goods: nothing drawn.",[1056,1012,1376,1248]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, 171/1 Crawlers' Nest [S], round r0

No feedback and no findings were open. The drawing is the original's; only the places below changed.

## Changed

- **Middle chamber (row 1)**: the old ledge at the end of the north-east tunnel is replaced by an upper floor: rock shelf, plank loft, top of the wine press and the ramp down to the chamber floor. The chamber's wall under the shelf is on `walls-hidden`. The wall beside the ramp now takes in a small bay of walked floor.
- **Boulders gone**: five outlines and their floor holes removed, in the west, north, middle and south-east chambers.
- **Decks of the west, north and south-east chambers (rows 2, 3, 4)**: ledges along their high edges, open at the ramps.
- **Crossing (row 7)**: the bend south of it is redrawn after this map's rock.

## Left as it was, on purpose

- Rows 5, 6, 8, 9, 10, the deck in the middle chamber and the niche of row 7: low decks, plain floor.
- Rows 11, 12, 13: posts, sacks and goods, too small to draw.
- Barrel racks, shed fronts and the south loft of the middle chamber: furniture or out of reach.
- Exit and passages: same places as before, all open.

## Moved on purpose

- The ramp is drawn about 7 px wide; it is about 3 px in the data.

## Checks

- `reach`: the exit and both passages are open, no islands.
- `lint`: two loose ends, both at the ramp of the west chamber's deck, meant.
- `doors`: reports "no line" at all 7 doors. They stand in the tunnels, which are open there; unchanged from the original.
- `drops`: many are still listed. I looked at those in the table's places and read through the longest entries of the rest of the `nest` trim, not every one. Most of the tallest in `loft` lie outside the middle chamber, where the surveyor says not to use that trim.

## Unsure

- Whether the deck edges are wanted. The game map has none; W-05 asks for them.
- Whether the middle chamber's deck should have its short edges of 1.3 to 1.7 yalm too. I left them out, as the spot is already full.
- Whether the top of the wine press should be floor or only the decorator's landmark.
- The crossing's bend leaves the game map's line by up to about 11 px.
""")

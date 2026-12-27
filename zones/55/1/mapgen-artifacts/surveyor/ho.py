import json
C=["cartographer","reviewer"]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
e("middle-rocks-closed",C,"Two big boulders with a third rock wedged between them run from the cliff to the water. There is no way through: the west and the east beach are separate here, as on the game map. The ground under them is inside solid rock and is marked as not floor. The wall preview has only pieces of this wall.",[236,270,247,289]),
e("gate-rocks",C,"Three gates: two solid boulders each, with a frame of planks (doors _1jx, _1jy, _1jz) between them. The way is the gap between the boulders, partly hidden by planks and by the foot of the rocks. The boulders stay in the picture whole; the game map draws them as round shapes. Their tops and the ground inside them are not floor. The preview outlines them only in part. Two of the gates are in this box and near [272,236,291,252]; the third is at [243,316,255,335].",[209,254,226,271]),
e("ship-is-floor",C,"This ship is the way between the beaches: a rock ramp and planks at each end, and its deck is floor. The game map draws it as a walkway. Masts and sails are cut. Lines on the deck are steps, rails and hatches. A small part of the main deck runs under the raised stern deck and does not show.",[292,256,307,301]),
e("wreck-not-floor",C,"The broken ship is not on the game map. The data has one flat plate over it at 8 yalms, wider than the deck, and I found no way up from the beach at about 1 yalm, so it is marked as not floor. It still shows in the picture, with a hole where its raised deck is cut. Its traced lines are no walls.",[263,209,284,226]),
e("west-end-rocks",C,"Stepped cliff rocks close the south beach at its west end. Their tops are marked as not floor; the low strips at their foot are still floor in the data. The game map ends the beach here with a coast line. The diagonal lines of the preview are edges between the steps.",[192,303,210,321]),
e("rocks-kept",C,"Single rocks and rock pillars left whole, no floor on top: here, and near [299,255,307,264], [277,273,282,277], [278,287,285,294] and [266,199,277,209].",[248,273,258,283]),
e("cut-shapes",["reviewer"],"Removed: cave ceilings, the cliffs more than 3 yalms over the floor, and masts and sails. The game map draws none of them as shapes of their own; the foot of the cliffs stays as the edge of the floor.",[175,150,370,350]),
e("cave-ends-open",C,"The cave ends in straight edges at the north and the east where the data was cut: passages to 55/9 and 55/2, not walls. The preview closes both. The beach edge at [226,176,238,182] is a cut to 55/9 as well.",[258,159,273,177]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 55/1 Ilrusi Atoll, r0

One trim, `atoll`: the beaches, the caves with their ceilings off, the plank bridges and the ship people cross. The cover passes: 98.1% of the target and of the whole floor, after the floor below was taken out of the count.

## What is removed
- Everything more than 3 yalms over the floor: cave ceilings, the upper cliffs, masts and sails.
- Kept whole: the boulders of the gates, single rocks, the rocks at the west end, and the two rock ramps to the ship.

## What is marked as not floor
Without these marks the cover would not pass, so please check them.
- Tops of the boulders, and of the rocks at the west end: hilltops.
- Ground that runs on inside solid rock, under the boulders and the ramps to the ship. The style guide does not list this case. I set boxes by eye, so narrow strips at their edges may be wrong.
- The broken ship in the north-east. The data calls it reached; I found no way up, and the game map leaves it out.

## Remarks and findings
None in this round.

## Unsure
- Whether players can get on the broken ship. If they can, take out the last `notfloor` of the trim and show its deck.
- Whether players can climb the rocks at the west end. The data says so; they look like cliff.
- About 1.9% of the target stays hidden: strips under bridges, under small rocks, at the gates and under the stern deck of the ship.
- Tracing has the default settings; I tried no others. The preview has no full line round the boulders.
""")

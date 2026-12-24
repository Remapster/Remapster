import json
def e(i,t,b,f=("cartographer","reviewer")): return {"id":i,"for":list(f),"text":t,"applies_to":{"box":b}}
h=[
e("three-trims","Take the street, the plank walks (0), the landings before the guild doors (-4) and the Cathedral's ground floor from the street trim. Laborman's Way is stacked: its stone yards (-12) run on under the plank walks at the south, east and middle, and the lower trim shows them there. Outside their own part, lower and gallery repeat the street trim.",[140,65,225,212]),
e("lower-cut-edge","The lower trim cuts Laborman's Way at one height, -4.3, so stairs that climb past it end in mid-air and there are white gaps beside them (about 199,152 and 197,190). Those edges are no walls: take the stairs whole from the street trim.",[190,132,216,198]),
e("guild-halls","Each guild has an upper hall behind its street door (rooms 350 and 351, -4) and a lower hall (349 and 352, -12), joined by a stair hall with a stair on each side. Upper halls: street trim. Lower halls and stair halls: lower trim.",[140,65,182,196]),
e("rooms-350-351","Rooms 350 and 351 show at 94 and 95 %: the wall of the guild building (uwa_r_gild01) covers a strip along their edge. Their floor and shape can be read.",[143,74,171,178]),
e("cathedral-storeys","The Cathedral has three storeys: ground floor at 0 with room 359 (street trim), basement room 360 at -6.5 with its stair and lobby (lower trim), gallery at 6.5 to 11 with its stairs and room 361 at 11 (gallery trim). In the street trim the stairs up stop at 3.5, where it is cut. The brief gives room 361 a second storey at 17: that is the top of its ceiling panels, not a floor, and is marked as not floor.",[365,180,435,236]),
e("cathedral-roof","The game map draws the Cathedral as a gold cross of roofs. All three trims remove the roofs, as three storeys of floor lie under them. View it untrimmed for the outline.",[365,175,440,250],("cartographer","decorator","reviewer")),
e("water-under-guild","The surface at -20 beside and under the blacksmiths' lower hall is black water like the channels, not a way. The part under the hall's floor shows in no trim.",[162,176,181,193]),
e("ground-under-houses","Shown in no trim: ground under the raised floors of the Consulate of Windurst and Justi's Furniture (0.2, the rooms are at 2 and 2.3), and water under the bridge at the way to the Residential Area (-8, bridge at 0). The rooms and the bridge show; nothing needs drawing for what is under them.",[215,258,368,297]),
e("roof-tops-bare","The data counts wall and roof tops at 10 to 21 yalms as reached floor, for instance over the inn and the consulates. Nothing is drawn there even untrimmed. They are roofs: draw no floor for them.",[100,205,420,330]),
e("scene-past-exits","The square of grass in the west (24-56, 253-285) and the paved square in the south (291-317, 416-442) are scenery past the exits to West Ronfaure and Southern San d'Oria. They are left standing; draw no more of the way past an exit than the style guide says.",[20,250,320,445]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Northern San d'Oria (231/0), surveyor, r0

The cover passes: 98.6 % of all floor shows in some trim (street 98.7 %, lower 98.8 %, gallery 98.7 % of their targets).

## Trims

- **street**: the street, the Parade Ground, the plank walks of Laborman's Way, the ground floor of the Cathedral and the rooms on this level. Roofs go 3 yalms over the floor; the Cathedral is cut at 3.5.
- **lower**: Laborman's Way cut at -4.3, for the stone yards under the plank walks and the two lower guild halls; the Cathedral cut at -1, for its basement.
- **gallery**: the Cathedral cut at 14.5, for the gallery, the stairs to it and the room at the top.

Three are needed because the Cathedral has three storeys of floor above one another. Outside their own part, lower and gallery look like street.

Marked as not floor: the ceiling panels of the Cathedral's top room, and its cornices, statues and roofs over 12 yalms.

## Not shown

- Ground under the raised floors of the Consulate of Windurst and Justi's Furniture, and water under the bridge to the Residential Area and under the blacksmiths' lower hall.
- Roof and wall tops the data counts as floor, but where nothing is drawn.
- The Cathedral's roof, which the game map draws as a gold cross: floor lies under it.

## Remarks and findings

None were open.

## Unsure

- Rooms 350 and 351 show at 94 and 95 %; a wall covers a strip at their edge.
- In the lower trim, stairs of Laborman's Way are cut off at -4.3. They are whole in the street trim.
- Whether the Cathedral's basement and gallery should both be drawn over its ground floor, or some of it only as rooms, is left to the cartographer.
""")

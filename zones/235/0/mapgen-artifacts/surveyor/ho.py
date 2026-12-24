import json
C="cartographer";R="reviewer"
H=[
("two-trims",[C,R],"street shows every street, square and bridge and all shops at street level. upper-shops shows only the upper rooms 285, 286, 287 and the terraces in front of them, over rooms 275, 276, 279. Use upper-shops for nothing else.",{"box":[155,305,204,354]}),
("terraces",[C,R],"The pale areas in front of the upper rooms (height 16.4) are open terraces, each on the roof of the shop below. The data counts them as reached floor, but I saw no door from the upper room to its terrace; the doors _6j9, _6jb and _6jd open on the way behind the shops.",{"box":[155,305,204,354]}),
("upper-rooms-share",[C,R],"The upper rooms 285, 286 and 287 show 80 to 86 percent in the cover. The rest is the top of their ceiling at height 20.1, which is no floor. Their real floor at 16.0 shows whole.",{"box":[155,305,204,354]}),
("auction-hall",[C],"The hall behind the auction house counter: the floor at 15.05 shows only up to about x 152. West of that the game's data has no floor and the picture shows the water far below as a black area. That black area is no opening; the outer wall of the building is the curved one at x 138 to 142.",{"box":[138,238,176,288]}),
("black-shop-floors",[C],"The black areas inside the shops are their real floor, textured black, or dark patches of it. They are no holes. White strips there are places between walls where nothing lies below.",{"box":[232,134,412,322]}),
("shop-ledges",[C,R],"The narrow rings 3 to 6 yalms over the street round the shop fronts (also in walkable.geojson and in the brief as floor behind doors _6j0, _6j1, _6j3 to _6j6) are ledges and roof edges, marked as not floor. Draw no back passage from them. The shops' side wings at street level are real floor nobody walks on.",{"box":[232,134,412,322]}),
("carts",[C,R],"Two carts stand on the square south of the canal, which the game map draws. Their canopies are removed, the carts under them stay. The floor pieces P21 and P22 of the brief are the canopy tops, no floor.",{"box":[243,279,279,299]}),
("roof-edges",[C],"The floor pieces P23, P24 and P25 of the brief are roof edges of the round shops, no floor.",{"box":[155,305,204,354]}),
("landmarks-kept",[C,R],"The street trim keeps the factory building, its chimneys, the round tanks, the furnace yard with its five rings, and the two water pipe bridges to the western cliff. They have no walkable floor under them, and few of them have wall lines: draw them from the texture picture.",{"box":[85,140,385,280]}),
("gate-cliff",[C,R],"In the street trim the cliff west of the West Gate is cut away between y 335 and 400, since it covers the tunnel to South Gustaberg. The game map draws the cliff edge there as one line with the rest. The untrimmed view and the upper-shops trim show it.",{"box":[104,330,165,402]}),
("removed-shapes",[R],"Shapes of the game map the street trim removes: the roofs of the shops, the auction house and the round shops, as their floors lie under them; the two gate towers beside the way to Port Bastok, the arches and roofs over the crossing to Metalworks, and the gate house at the West Gate, as they stand over the street or are cut at 3 yalms over it.",{"box":[126,113,412,362]}),
]
json.dump([dict(id=a,**{"for":b},text=c,applies_to=d) for a,b,c,d in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, Bastok Markets (235/0), r0

There were no remarks for me and no open findings. The cover passes: street 99.8%, upper-shops 99.5%, all floor 99.2%.

## Trims

- **street**: everything more than 3 yalms over the floor is cut. Two lower cuts clear the roof ends of the shops in the east, which stand over floor nobody walks on. Shop awnings and the canopies of the two carts are dropped. Kept, as the game map draws them: the carts, the factory with its chimneys, tanks and furnace yard, the water pipe bridges, and the harbour cliffs.
- **upper-shops**: the upper rooms of the three round shops and their terraces. They lie over the street-level shops, so they need a trim of their own.

## Not floor

- Ledges and roof edges of the shop fronts, with awnings, signs and planters.
- Canopy tops of the two carts.
- Roof edges of the three round shops.

The data calls all of these reachable. They are 3 yalms or more over the street, or over the upper rooms.

## Unsure

- **Terraces of the round shops.** I counted them as floor, as the data does. I saw no door to them.
- **Auction house.** West of about x 152 the data has no floor. The remark `auction-hall` asks for the hall as floor; its box starts at x 151, so it should fit.
- **Cliff at the West Gate.** It is cut away in the street trim so that the tunnel to South Gustaberg shows. The cliff edge there must come from the untrimmed view.
- **Upper rooms.** The cover gives 80 to 86%. What is missing is the top of their ceilings, not floor.
- **Wall lines.** Default tracing. Some follow the water's edge or the ends of the data, and the tanks, chimneys and furnace yard have almost none.
""")

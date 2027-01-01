# Review r0, Port Bastok (236/0)

All 55 cells looked at. No new finding. F015 is fixed and the remark ticket-2026-12-31 is followed: Harbor Way has the type region, at (864, 785), and is clear of every line. Nothing sends the map back.

North Gate and Drawbridge keep the type door. I tried region on both: Drawbridge crosses the bridge's east wall and both deck lines, and North Gate found no free place between the passage, the land edge and the line south of it (over 200 places tried). svgq.py labels passes a few places from 12 px west of today's on, but there the word North lies over the dashed side of the passage, which the check does not count.

## Routes

- Bastok Markets to Harbor Way: D-11, D-9, D-8, D-7, E-7, F-7, F-6. Clear; both stairs at the pools are open.
- Harbor Way to the back yard and the warehouses: G-6, H-6, G-5, F-5. Clear by the two stairs.
- Harbor Way to the quay: H-6, I-6, I-7, H-7. Clear by the quay's stair.
- Quay to the back yard, under Harbor Way: H-7, H-6, H-5. The street's edge is closed over both mouths now, as the remark asks. Only the two dashed lines tell of the tunnel.
- Harbor Way to the three gold houses: I-6, I-5, J-5, J-6, K-6. Clear, each stair open at top and foot.
- Harbor Way to Beligen Square: I-6, J-7, K-7, J-8, K-8. The lower flight goes under the landing; the dashed wall shows it. The line across the flight is the landing's edge (handoff landing-over-stairs).
- Beligen Square to North Gustaberg: K-7, L-7, L-6, M-6. Clear.
- Beligen Square to the Residential Area: J-8, J-9, J-10, J-11, J-12, J-13. Clear; the side square joins the drawbridge by its stair.
- Air Travel Agency to the airship pier: G-7, G-8, H-8. The terrace is reached through the agency, which is one gold shape (R-06), so the map does not show the way in. The pier's end is closed, with the ship beside it.
- Steaming Sheep terrace and Galvin's to the western piers: E-7, E-8, F-7, F-8. Clear.

## What I am unsure of

- **The tunnel.** With both edges closed, a player on the quay or in the yard sees no opening, only the dashes. The remark, F-07 and the game map all have it so.
- **The airship over its pier.** One propeller covers a piece of the pier's south edge at about (917, 1028), and some floor people walk on. Its place and size come from the game and the remark says to keep it, so I raised nothing.
- **Drawbridge and North Gate.** They are now the two faintest names on the map. N-03 says a bridge never takes the type of a door, but the ticket leaves them where no larger type fits, and none does. A larger Drawbridge would have to stand beside the bridge, on the water; that is for the editors to decide.
- **Loading platform in the back yard (H-5, I-5).** The game map gives it a pale yellow. People walk on it, so it stays floor.
- **Tone by height.** The floors look nearly alike from about -9 to 13 yalm. Ledges and shadows tell the levels apart.

## What the checks still list and is right

- Reach: the closed ways at the shops, the agency and the warehouses are doors under gold shapes (R-06). The island at the ore heaps is floor nobody walks, under the heaps.
- Doors: _6ku stays shut (handoff airship-pier), _6kv and _6kw belong to the ship, _6ke is the drawbridge itself.
- Lint: the loose ends are stair rails, or end on the agency's gold shape.
- Labels: Dalha River is measured against the ship's empty box.
- Leaders: the three of the west side are set by labels-west-side; the two of the warehouses run as on the game map.
- Decor: the crane, piers and turrets lie on the wall line on purpose.
- Drops: the six left are 2 yalm or less and under 2 yalm long, single spots and no edge of a street. I judged them by their positions, not each in a crop.
- Drops of stops.geojson: they lie inside the agency and the restaurant, at the bridges over the water, at the side square, which has a stair, and beside two terrace stairs. No red arrow is missing.

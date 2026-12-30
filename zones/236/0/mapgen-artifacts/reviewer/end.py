import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['K-13']="square's south-east corner closed, nothing drawn past it"
d['summary']="Port Bastok reads at a glance: every exit is reached, and walls, levels, water and names follow the data and the game map. Harbor Way's edge now runs on over both tunnel mouths, and the airship lies at its dock as asked. One blemish is left: Harbor Way is lettered in the small type of a door."
d['remarks']={
"cartographer:harbor-way-edge-over-tunnel":"followed: ledge-9 (992,733 to 1005,733) and ledge-10 (992,826 to 1005,826) are built wall lines that join the ledges on both sides without a gap; the tunnel's two dashed sides at x 992 and x 1005 end on them.",
"decorator:ships":"followed: ship is the stencil ship-airship with data-live=\"ship\" on landmarks, 204.8 px square, its middle at (971.3, 1079.4), turned 270 degrees; no gangway or outline beside it. The mark is in map.svg too. Dalha River moved down to (894, 1194) to stay clear of it; the drawn ship ends some 40 px above the name, so the 0 px of the labels check is only the stencil's empty box."}
d['new']=[{"role":"decorator","cell":"G-6/a3","box":[803,771,933,799],"ids":["street.harbor-way"],"severity":"low","category":"design",
"title":"Harbor Way is lettered in the type of a door",
"text":"street.harbor-way has the type door (26 px, 50 %), so the name of the main street is the faintest on the map. N-03 (2026-12-29) says the name of a street never takes the type of a building or a door, but the largest type that crosses no wall. Right: type region, as Rye Bridge has, with its anchor at about (864, 785). Tried with svgq.py labels: box 785 to 943 by 770.6 to 804.2, clear by 3.6 px of ledge-t57d4f and of every other line. That is 4 px west and 2 px down of today's place, so it stays where labels-west-side wants it. Also in: F-6."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Port Bastok (236/0)

All 55 cells looked at. One new finding, low, for the decorator: Harbor Way is lettered in the type of a door. None was open. Both remarks are followed: harbor-way-edge-over-tunnel and ships. Nothing sends the map back.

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
- **Drawbridge.** It has the type of a door too, against N-03. By my estimate the next larger type would run over the thin deck lines at y 1214 and y 1345, so I left it. The editors may want it larger all the same.
- **North Gate.** It is in the type of a door as well. I took it as the name of a gate, which N-03 does not list.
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
""")

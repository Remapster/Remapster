import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three low terraces beyond the great halls now have pale outer walls, and the ledges, hall walls, columns and floor are as before, with no arrow. The camp gates and both Nyzul Isle names asked for are in place. All ways are open and the walls join; nothing new is raised."
d['remarks']={k:"followed" for k in ("cartographer:ticket-2026-12-31","decorator:staging-point-name","decorator:camp-gates","decorator:nyzul-isle-at-the-stair")}
d['new']=[]
d['changes']=[
{"id":"F006","status":"fixed","why":"Akaden decided yes, and remark ticket-2026-12-31 asks for it. wall-9.2, wall-11.2 and wall-12.2 are pale and meet the full walls of the halls without a gap or a stub. The columns on the terraces, which this finding had also named, stay full, because the remark names the outer walls only."},
{"id":"F007","status":"open","why":"The label and its leader are unchanged and nothing in the data is new. Remark staging-point-name speaks of one Runic Portal in the hall, which fits the platform, but it does not say that the two entries of the table, 27 and 41 px away, mean it. Still a question for the editors."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of 72/5 (regeneration ticket #1861)

All 28 cells looked at. The ticket is done: the outer walls of the three low terraces are pale (wall-9.2, wall-11.2, wall-12.2). The ledges, hall walls, columns and floor are full as before, and no arrow came back. The four changed remarks are followed. F006 is fixed, nothing new is raised, and nothing goes back to a role.

## Unsure

- **The portals to Aht Urhgan Whitegate (F007, still open, for the editors).** The name points to the platform in the east hall. The two portals in the table of exits lie 27 and 41 px from it. Remark staging-point-name speaks of one Runic Portal in the hall, which fits the platform but does not settle it.
- **The columns on the terraces.** They stay full while the walls round them are pale, because ticket-2026-12-31 names the outer walls only. I cannot see here how the other maps of the zone and the Remnants draw them, so the zone review should compare.
- **The third entry to Aht Urhgan Whitegate, (1180, 1105).** It is the marker assault_seal, with no word on a portal, so it has no name.
- **The name at the covered way.** Nyzul Isle is on two lines and 9 px higher than remark nyzul-isle-at-the-stair says, to keep clear of the wall below. I take that as following it.

## Routes

The map has no exits and no passages, so the routes start at the teleporters.

- North-west teleporter (G-8) to the north hall (H-6), by G-7 and H-7: open; the hall ends at the ledge, and the pale terrace behind it shows that nobody gets there.
- North-west teleporter (G-8) to the west chambers (E-8, E-9), by F-8 and back by F-9 and F-10: open.
- West teleporter (G-9) to the north-west and south-west ones (G-8, G-9): open.
- North-west and south-west teleporters to the north-east and south-east ones (H-8, H-9), by the stairs, and between those two: open.
- South-west teleporter (G-9) to the south hall (H-11), by G-10 and H-10: open; the hall ends at the ledge as in the north.
- North-east teleporter (H-8) to the east hall (J-8), by I-8, I-7 and J-7: open up to the gate _20c, which stands shut and opens by examining it (camp-gates); the side chamber in I-7 is a dead end, as on the game map.
- South-east teleporter (H-9) to the east hall (J-9), by I-9, I-10 and J-10: the same, with the gate _20d; the side chamber in I-10 is a dead end, as on the game map.
- East hall to its west corridor (I-8, I-9): ends at a wall on purpose, at a closed door (west-stair); the name Nyzul Isle above it says where it leads.

## Checked and fine

- svgq lint, leaders and decor-check are clean. reach lists only the four places that handoffs call meant.
- svgq labels flags the grid line through Nyzul Isle / Staging Point; remark staging-point-name sets that place.
- svgq doors lists twelve doors with no line: ten are doorways of true width, open in the pictures, two of them with the camp gates, and two are _20r and _20s, where the floor is level.
- Drops without a line: 20 steps of 1 yalm, the shelf along the great windows and the feet of platforms. The other 36 have a drawn wall just beside them.
- The unseen walls in stops.geojson run along the three ledges, which are drawn without a gap.
- The joins of the pale walls with the north hall (west side) and the east hall (both sides), and the gate _20c, were looked at at zoom 16: no gap, no stub.
- The outline agrees with the game map, and gone.md lists nothing.
""")

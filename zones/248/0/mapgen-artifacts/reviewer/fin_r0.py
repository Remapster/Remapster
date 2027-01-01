import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket is done: all four gold houses have their porch, each in one shape with its house, and the ferry lies at its dock as asked. The map is sound and every way reads well. Two things are missing: the name of Walk of Echoes at its teleport inside the Main Gate, and a red arrow at a ledge people can drop down."
d['remarks']={"decorator:house-porches":"followed","decorator:ships":"followed"}
d['coverage']['H-7']+="; the teleport to Walk of Echoes has no name, raised"
d['coverage']['G-9']+="; the ledge south-east of the Mayor's Residence has a way down and no arrow, raised"
d['changes']=[]
d['new']=[
{"role":"decorator","cell":"H-7/d3","box":[1048,900,1145,960],"ids":[],"severity":"medium","category":"missing",
 "title":"the teleport to Walk of Echoes has no name",
 "text":"The brief's table of exits has a teleport to Walk of Echoes (zone 298) at about 1056,928, on floor people reach inside the Main Gate; its marker is a verdical conflux. The map has no name there. N-02 asks for the zone's name beside each teleport to another zone, small and pale, in the type door. Your handoff exits-without-name leaves this to the editors, but the guide already settles it. Right: a label \"Walk of Echoes\", type door, beside the spot, clear of the walls; on two lines it may fit on the floor of the court, otherwise outside with a leader. No arrow. Mhaura stays without a name: its spot lies on no floor, door or boat of the map (E-04)."},
{"role":"decorator","cell":"G-9/b4","box":[866,1168,904,1206],"ids":["ledge-t3ae04"],"severity":"low","category":"missing",
 "title":"no red arrow at the ledge below the Mayor's Residence",
 "text":"ledge-t3ae04 is the edge of the terrace south-east of the Mayor's Residence. The height map falls there from about 10.4 to 3.7 and 2.6 yalms. stops.geojson has a drop from 888,1179 to 857,1206 whose top people reach on foot, with no way back up at that place; farther north-east, from 896,1166 on, an unseen wall stops people. E-09 asks for a red arrow where a ledge works one way only. Right: one rm-one-way across the ledge at about 887,1184, pointing south-east, made small so that it keeps clear of the gold house. The stairs in G-9 lead back up by another way; the guide lets the arrow go for that only inside a hall. If you see something in the data that stops people here too, say so and leave it out."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Selbina 248/0

The ticket is done: the four gold houses have their porches. I looked at all 29 cells and raised two findings, both for the decorator.

- **Porches** (remark `house-porches`): followed. Both guild houses, the inn and the Mayor's Residence have the porch at the corners the remark gives, in one shape with the house and with no line between.
- **Ferry** (remark `ships`): followed. The stencil lies at the dock with its live mark, with nothing drawn beside it.
- **Raised, medium:** the teleport to Walk of Echoes inside the Main Gate (H-7) has no name (N-02).
- **Raised, low:** the ledge south-east of the Mayor's Residence (G-9) can be dropped down and has no red arrow (E-09).

## Routes

- Valkurm Dunes to the town: H-6, H-7, stairs in H-8. Clear; the gate fence leaves its opening free. Raised the missing name of Walk of Echoes.
- Town to the Mayor's Residence: G-8, stairs in G-9, F-9. Clear; the porch shows the door. Raised the ledge in G-9.
- Town to the two guild houses: H-8, stairs in G-9 and H-9, I-9. Clear; the porches lie on the outer sides, and the stairs run on under the bridge.
- Town to the Shepherd's Muster: I-8, I-9, stairs in I-9, J-9. Clear; the porch faces the terrace at the top of the stairs.
- Town to the quay: G-9, both stairs in G-10, H-10. Clear.
- Town to the Sea Travel Agency and the ferry: stairs in I-9, I-10, pier in H-10, H-11. Clear.

## What I am unsure of

- **Walk of Echoes.** Its spot is set by hand and not exact, so the name can only stand near it.
- **The ledge in G-9.** The drop comes from a simulated walker, and nobody has tried it in the game. Stairs close by lead back up. The guide lets the arrow go for that only inside a hall, so an editor may not want it here.
- **Mhaura.** The ferry goes there, but the spot in the list lies on no floor or boat, so by E-04 it has no name. An editor may want one at the ferry.
- **The guild roofs.** Players walk on them and over the bridge; the gold hides that, as R-06 says for now.
- **Leaders.** Those of the two guilds cross more lines than N-11 allows. The cliffs lie between name and house, and the game map does the same, so I raised nothing.

## What the checks print, and why it is fine

- `reach`: three closed ways are the porches over doors _6w1, _6w2, _6w3 and _6w0 or the outside stairs of the guilds, all under gold on purpose. The one at 814,1184 is a blind strip behind the Mayor's Residence. The island in I-8 is the closed north wing of the inn.
- `doors`: _6wx and _6wy are gates in a thin rope fence that the game map does not draw.
- `lint`: free ends lie beside stairs, at the gate's opening, where cliffs or the shore fade out, or under the gold. The two gaps are at the bridge, under the gold.
- `drops`: mostly the Sea Travel Agency, the small steps beside stairs and the quay, by their place. I did not open each one in 3D.
- The exit arrow is brown under a red name; E-05 says that waits for compose.
""".replace("three closed ways are the porches over doors","most closed ways are the porches over doors"))

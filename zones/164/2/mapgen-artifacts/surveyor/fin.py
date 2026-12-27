import json
t=json.load(open('out/trim.json'))
for o in t['trims'][0]['ops']:
    if o['why'].startswith('tops of the door arches'): o['why']="tops of the door arches, inside the wall over the doorways, and of high crate stacks and wardrobes; the real floor is about one storey lower"
json.dump(t,open('out/trim.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"west-corridor-ends","for":["cartographer","reviewer"],"text":"The three arms of the cross-shaped corridor end at a wall with crates and boards before it, west at x 188, north at y 268, east at x 212. Seen in 3D they are dead ends, no passages: close them.","applies_to":{"box":[187,267,213,282]}})
for r in h:
    if r['id']=='removed-from-view': r['text']="The trim removes ceilings, door arches, the hut roofs, and what hangs from the ceilings: lamps and the iron racks in the corridors, which have no walkable floor. The game map draws none of these, so no shape it draws is lost."
    if r['id']=='blind-doorways': r['text']=r['text'].replace("with no room behind them in the data.","with no room behind them in the data. The one looked at in 3D, (217,252), has a shut door.")
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 164/2, Garlaige Citadel [S], round r0

## The trim

One trim, `citadel`. The map has one real floor nearly everywhere, so one picture shows it all. It is cut 3 yalms over the floor, which takes off ceilings, vaults, door arches, lamps and hanging racks. The roofs of the two open huts in the caves are dropped, so that their wooden floors show.

The cover passes: 99.1 % of the target and of all floor.

## What is marked as not floor

- **Slab at -3 yalm, 3584 square map units.** Square blocks under the halls. Nothing is drawn on them on any map of the zone. The data says players reach them, and the cover lists them under "Floor no picture shows". The halls' real floor is at 0.
- **Ceiling tops** at 7 and 13 yalm, the tops of door arches, two gate portals, and one piece of cave rock.
- **Furniture and stores**: crates, barrels, shelves, wardrobes, beds, tables.
- **Hut roofs** in the caves.

With these marked, the cut follows the real floor. Before, it rose along the walls and left strips of ceiling and shut doorways.

## Remarks and findings

None this round.

## Wall lines

Default settings; 141 lines in the preview. Side walls are missing along some stairs, and furniture leaves short hooks in the rooms. Both are in `handoff.json`.

## Unsure

- The -3 slab: that it is no floor rests on nothing being drawn there. It was not tested in the game.
- The cave platform at (293, 261) hides about 6 square map units of cave floor. It was kept, as it is real floor in front of the gate _mkg. Its ladder may not be climbable.
- Six doorways have no room behind them, while the game map draws rooms behind the inner ones. Only one door was looked at in 3D.
- The wooden stage at (255, 280) lies partly in rock; its outline needs a look when drawn.
""")

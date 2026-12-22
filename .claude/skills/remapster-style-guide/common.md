# Common guide

Holds for every map. Px are those of the 2048 px map. A name and date show who decided a rule.

## The aim

- A map is the game map made better: its composition and hand-drawn look, with true shapes, and with the floor it leaves out. (Akaden, 2026-12-15)
- It looks drawn by hand, not like a scan or a technical drawing. (Akaden, 2026-12-15)
- Shape and place come from the data. What is shown, what is stressed and how it is drawn come from the game map. (Akaden, 2026-12-22)
- Nearly one colour: ochre and brown. Only water, ponds, farms and gold buildings add another; snow and sand stay ochre.
- Simple shapes with few points, on whole px. Lines that meet share an end point. (Akaden, 2026-12-17)
- Colours, widths and dashes come from the classes in `tokens.css`.
- North is up, and light comes from the north-west.

## Walls

- **Lines follow the ground.** Beside brick, tile or planks a wall is built: `rm-s-wall_built`, straight. Beside rock, sand, grass or snow it is natural: `rm-s-wall`, uneven. This goes by the ground at each place, whatever the map's type. (Akaden, 2026-12-17 and 2026-12-22)
- Draw a natural wall as a plain line. compose gives it the uneven, hand-drawn edge.
- Walls reach their corners and join. No wall crosses a way people walk.
- Outside rooms, every cliff edge and every drop people cannot walk up, about 1 yalm, has a line. (Akaden, 2026-12-17)
- Lower steps, kerbs, counters and posts have none, unless the game map draws one. (Akaden, 2026-12-17 and 2026-12-22)
- Simplify as the game map does: long straight runs, no small nooks or jogs. A nook under 1.5 yalms deep or 2 yalms wide can go. A hole under 9 square yalms, such as a post or planter, is no wall.
- A thin building with less than 2 yalms of floor round it is one line.
- A sunken channel has one line along each long side, from end to end.

## Floor

- **The fill follows the ground too:** `rm-f-floor_built` on laid floor, `rm-f-floor_field` on natural ground. One map can have both. (Akaden, 2026-12-22)
- Every floor people can walk on shows. (Akaden, 2026-12-15)
- Small floor nobody walks on is floor too: under a fountain, behind a counter, under a planter. (Akaden, 2026-12-15)
- A whole part of a map that players cannot reach is drawn, unless a remark leaves it out. (Akaden, 2026-12-22)
- Where the data has no floor, none is drawn, except the short way past an exit.
- Where floor begins that the game gives no map, the map ends. That is no gap. (Akaden, 2026-12-22)
- Not floor: carts, crates, canopy tops, roof ornaments, and hilltops nobody can reach. Nor the decks and cabins of ships and airships, unless the ship is the map. (Akaden, 2026-12-20)
- What the game map draws stays, such as fountains, towers, bridges and stairways that leave the zone, as long as it hides no floor people walk on. That holds for a bridge nobody reaches as well. (Akaden, 2026-12-20)
- A bridge, or a storey above another, is plain floor on the upper level with solid edges. What lies below runs on under it, its walls dashed.
- No stairs and no treads. A change of height without a wall is plain floor. (Akaden, 2026-12-19)

## Rooms

A room is a place people enter and leave by its own door. A hall they walk through to get on is street, drawn as floor with walls. (Akaden, 2026-12-22)

- One thin outline, `rm-s-detail`, open at each door, as wide as the door, and nowhere else. (Akaden, 2026-12-19)
- The opening is the door: there are no door symbols. (Akaden, 2026-12-19)
- Rooms one above the other each have their own outline, even where the lines cross. (Akaden, 2026-12-19)
- Floor behind a door is a room, unless the game map draws it as street.
- The cartographer leaves rooms empty. The decorator adds something where it helps; counters are optional and have no shading. (Akaden, 2026-12-17)

## Exits, passages and covered ways

An exit leads to another zone. A passage leads to another map of the same zone.

- The wall is open at every exit and passage, and where the floor ends at the edge of the data.
- The way past an exit is drawn as far as the game map draws it. Where it draws none, a short piece of at least 32 px is enough. Its far end is open; compose makes it faint, gives it thin sides and fades the end. (Akaden, 2026-12-22)
- A drawing never says which map a passage leads to. (Akaden, 2026-12-22)
- Exits, ramps and passages line up on both maps, and both sides are open.
- **A covered way through rock** has the colour of the land, `rm-f-paper`, and thin sides, `rm-s-detail`. Its mouths are open, with no line across. It counts as floor. (Akaden, 2026-12-22)
- A drop or gate that works one way only is a red line, `rm-s-decoration rm-c-one_way`, with a small triangle, `rm-f-one_way`.
- A lift is a plain platform with the label "Elevator". (Akaden, 2026-12-22)

## Water

*The colours and pond edges stay as they are until Akaden and Spalose have talked about them.*

- Water lies under the floor and stops at it. (Akaden, 2026-12-16)
- It is drawn where the game map shows it, inside the water of the data, up to its shore line.
- The cartographer outlines the shore where ground meets water. The decorator draws the water, and the edges of ponds and basins inside the floor. (Akaden, 2026-12-22)
- Islets that only the game map has are drawn, though the data shows open water there. (Akaden, 2026-12-21)
- Open sea reaches only a little way out, and compose fades it. It ends without a fade at a drawn line within 8 px. No paper-coloured shape lies over the fade.
- `rm-f-water` is for sea, lakes and rivers, `rm-f-pond` for ponds and springs. A plain wash, no ripples. Ponds have an edge, `rm-s-water_edge`; open sea has none.

## Landmarks and decorations

- Every landmark of the game map is there, drawn as the game map draws it: outline and inner shapes, `rm-s-building`, and gold, `rm-f-building`, only where it fills. If that is unclear, outline only. (Akaden, 2026-12-20)
- A landmark's shape stays whole. If a label does not fit, the label moves. (Akaden, 2026-12-20)
- Decorations explain the place: trees, planters, plinths, why floor is not walked on.
- Plain solid lines and flat fills: no shading and no hatching. Dashes only from `rm-s-trail`. (Akaden, 2026-12-17)
- A stencil keeps its own size and is not turned.

## Labels

- A name comes from the game map or the data, never from memory.
- A label stands where the game map prints it, at that size. If it does not fit there: wrap it, take the next smaller type, or move it out with a leader. (Akaden, 2026-12-22)
- Text lies between two horizontal grid lines, which run every 128 px from 64. Text turned on its side lies between two vertical ones. (Akaden, 2026-12-17)
- A label crosses no wall. It keeps 3 px from every line, stays inside the frame, 64 to 1984 px, and lies on water only if it names the water.
- Streets and squares are named inside their shape, turned along a slanted street.
- Sizes in px: exit 42; place and building 34; region and water 30; door 28.
- Labels have no halo.
- Places have labels. Enemies, chests and characters are markers in Remapster, not part of the drawing. (Akaden, 2026-12-22)

**Leaders**
- Only a label far from its place needs one: more than about 40 px for a building or door, 80 for an exit, 100 for a place or region.
- A shop's leader ends on that room's floor. It may cross its own building, the edges of water and one line more. It never runs along a line, and two leaders side by side keep 12 px apart. (Akaden, 2026-12-19)

**Exits**
- The label is the zone's name alone, with no second line such as "(Map #2)". (Akaden, 2026-12-22)
- The arrow starts where the drawn road ends. The label moves to fit.
- Exits to the same zone within 160 px of each other share one label.

## Shading

compose shades; the cartographer may set its three heights. *The height tone stays as it is until Akaden and Spalose have talked about it.*

- The floor's tone shows its height: the main floor is plain, higher floor lighter, lower floor darker. A map with little height hardly changes colour. (Akaden, 2026-12-16 and 2026-12-21)
- On flat floor the tone is even. A raise under about 1 yalm, or a patch under 40 square yalms, has no tone of its own. (Akaden, 2026-12-17)
- Floor is never darker than water.
- No drop shadows and no automatic shadows. (Akaden, 2026-12-17)

## Several maps of one zone

- One spelling for one place, one style for one kind of thing, one drawing for one landmark.
- Floor belongs to one map. Only a strip at a passage is on both.
- Walls, water, heights and level of detail look as if one hand drew them.

## Not built yet

These are planned, and no finished map has them. A map without them is complete.

- the title banner, nation header, grid letters, compass, legend and small picture of the floors
- papers in other colours for [S] zones, Abyssea, Dynamis and Escha, painted backgrounds, and the torn or clean edge of the map
- the ochre band inside the edge of natural floor, and the soft shadow under ink lines
- the lettering for the names of seas
- signs for warps and for the starting point of a battlefield
- links to other maps

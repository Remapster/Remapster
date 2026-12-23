# Common guide

Holds for every map. Px are those of the 2048 px map.

- **Ids** such as W-05 name a criterion. One that stands in several files is split by type.
- **A name and a date** after a sentence: that editor decided what stands before it, back to the last mark. `(proposed, ...)`: not decided yet. No mark after it: how the maps have been drawn so far. All count the same while you draw or review.
- **Under discussion**: the editors are still talking about it. Until they decide it holds as written, like every other rule.

## The aim

- **M-01** A map is the game map made better: its composition and hand-drawn look, with true shapes, and with the floor it leaves out. (Akaden, 2026-12-15)
- **M-02** It looks drawn by hand, not like a scan or a technical drawing. (Akaden, 2026-12-15) Simple shapes with few points, on whole px. (Akaden, 2026-12-17) Lines that meet share an end point.
- **M-03** Shape and position are those of the game's data. What is shown, what is stressed and how it is drawn come from the game map. (Spalose, 2026-12-23)
- **M-04** The map is nearly one colour: ochre and brown. Only water, ponds, farms and gold buildings add another; snow and sand stay ochre, and so does lava. (Spalose, 2026-12-23)
  - Paper `rm-f-paper` (`#edd08e`), ink `rm-f-ink` (`#432206`), farms and grass `rm-f-vegetation` (`#8dae7a`, 50 %).
- **M-05** Colours, widths and dashes come from the classes in `tokens.css`.
- **M-06** North is up, and light comes from the north-west.

## Walls

- **W-01** **Lines follow the ground.** Beside brick, tile or planks a wall is built and straight. Beside rock, sand, grass or snow it is natural and uneven. This goes by the ground at each place, whatever the map's type. (Akaden, 2026-12-17 and 2026-12-22)
  - Built: `rm-s-wall_built` (`#432206`, 3 px). Natural: `rm-s-wall` (`#432206`, 4 px).
  - Draw a natural wall as a plain line. compose gives it the uneven, hand-drawn edge.
- **W-04** Walls reach their corners and join. No wall crosses a way people walk.
- **W-05** Outside rooms, every cliff edge and every drop people cannot walk up, about 1 yalm, has a line, the ledge. Lower steps, kerbs, counters and posts have none. (Akaden, 2026-12-17) A low step that the game map draws may have one. (Spalose, 2026-12-23)
- **W-07** Outlines are as simple as on the game map. Built walls run long and straight, a natural edge keeps its shape, and small nooks and jogs are left out. A nook or bump under 1.5 yalms deep or 2 yalms wide can go. (Spalose, 2026-12-23)
- **W-08** A hole under 9 square yalms, such as a post or planter, is no wall. A free-standing fence, stone wall or other thin thing is left out when it is small. It is drawn when it is big, or when there are many and they change how a player walks through the zone. A sunken channel has one line along each long side, from end to end. (Spalose, 2026-12-23)

## Floor

- **F-01** The floor colour follows the ground: one for laid floor, one for natural ground. One map can have both. (Spalose, 2026-12-23)
  - Laid: `rm-f-floor_built` (`#f1daa4`). Natural: `rm-f-floor_field` (`#f0d396`).
  - Natural ground is darker than the bare paper: darkest along its inner edge, `#e3bd73` at the wall, fading softly over about 80 to 100 px to about `#eac883`. The land outside stays bare paper. (Spalose, 2026-12-23) **Not built yet:** the class still has its lighter colour. Use the class, and add no darker edge by hand.
- **F-02** Small floor nobody walks on is floor, as under a fountain or behind a counter. (Akaden, 2026-12-15) So is the floor under a planter. Every floor people can walk on shows.
- **F-03** A whole part of a map that players cannot reach is drawn too, unless a remark leaves it out. (Spalose, 2026-12-23)
- **F-04** Where the game's data has no floor, none is drawn, except the short way past an exit or passage. Where floor begins that the game gives no map, the map ends, and that is no gap. (Spalose, 2026-12-23)
- **F-05** Not floor: carts, crates, canopy tops, roof ornaments, hilltops nobody can reach, and the decks and cabins of ships and airships that lie at a quay. Where the ship itself is the map, its deck is floor. (Spalose, 2026-12-23; ships at a quay: Akaden, 2026-12-16 and 2026-12-20)
- **F-06** What the game map draws stays, such as fountains, towers, bridges and stairways that leave the zone, as long as it hides no floor people walk on. That holds for a bridge nobody reaches as well.
- **F-07** A bridge is plain floor on the upper level, with solid edges. What lies below runs on under it, its walls dashed. A whole level above another is drawn the same way. (Spalose, 2026-12-23)
- **F-08** No stairs and no treads. (Akaden, 2026-12-19) A change of height without a wall is plain floor.

## Rooms

- **R-01** A room is a place people enter and leave by its own door, so floor behind a door is a room. If people walk through it to get on, or the game map draws it as street, it is street: floor with walls. (Spalose, 2026-12-23)
- **R-03** The opening is the door: there are no door symbols. (Akaden, 2026-12-19) A room has one thin outline, open at each door, as wide as the door, and nowhere else.
  - `rm-s-detail` (`#7e522e`, 1.5 px).
- **R-04** Rooms one above the other each have their own outline, even where the lines cross. (Akaden, 2026-12-19)
- **R-05** The cartographer leaves rooms empty. The decorator adds something where it helps; counters are optional and have no shading. (Akaden, 2026-12-17)

## Exits, passages and covered ways

An exit leads to another zone. A passage leads to another map of the same zone. A covered way stays on its map.

- **E-01** The wall is open at every exit and passage, and where the floor ends at the edge of the data. Exits, stairways, ramps and passages line up on both maps, and both sides are open.
- **E-02** The way past an exit or passage is drawn as far as the game map draws it; where it draws none, a short piece of at least 32 px is enough. It is faint, with thin sides, and fades out at its open end. (Spalose, 2026-12-23)
  - compose makes it faint, gives it its sides and fades the end. Draw only its floor.
- **E-04** A drawing never says which map a passage leads to. (Akaden, 2026-12-22)
- **E-08** **A covered way**, a tunnel or passage the game map does not show openly, has the colour of the land and two parallel dashed lines as its sides. (Akaden, 2026-12-23, after Spalose) Its mouths are open, with no line across, and it counts as floor.
  - Floor: `rm-f-paper` (`#edd08e`). Each side: `rm-s-trail` (`#7e522e`, 60 %, 2 px, dashes 7 and gaps 5).
  - Two such lines side by side mean a covered way and nothing else. The walls below a bridge (F-07) are dashed too, but in the dark ink of a wall.
- **E-09** A drop or gate that works one way only is a red line with a small triangle.
  - Line: `rm-s-decoration rm-c-one_way` (`#9c2f2a`, 2 px). Triangle: `rm-f-one_way` (`#9c2f2a`).
- **E-10** A lift is a plain platform with the label "Elevator". (Spalose, 2026-12-23)

## Water

*S-03 is under discussion: the colours stay as they are until the editors have talked about them.*

- **S-01** Water lies under the floor and stops at it. (Akaden, 2026-12-16) It is drawn where the game map shows it, inside the water of the data, up to or under its shore line.
- **S-02** Islets that only the game map has are drawn, though the data shows open water there. (Akaden, 2026-12-21)
- **S-03** One colour for sea, lakes and rivers, another for ponds and springs. A plain wash, no ripples.
  - Sea, lakes, rivers: `rm-f-water` (`#8f8c62`, 50 %). Ponds, springs: `rm-f-pond` (`#879a52`, 50 %).
- **S-04** The shore has a line where ground meets water. Ponds and basins inside the floor have a thin edge; open sea has none. (Spalose, 2026-12-23)
  - Edge: `rm-s-water_edge` (`#432206`, 60 %, 2 px).
  - The cartographer outlines the shore. The decorator draws the water, and the edges of ponds and basins.
- **S-05** Open sea reaches only a little way out, and compose fades it. It ends without a fade where floor or a drawn line is within 8 px. No paper-coloured shape lies over the fade.

## Landmarks and decorations

- **L-01** Every landmark of the game map is there, drawn as the game map draws it: outline and inner shapes, and gold only where it fills. (Akaden, 2026-12-20) Where that is unclear, outline only. (Spalose, 2026-12-23)
  - Outline: `rm-s-building` (`#432206`, 3 px). Gold: `rm-f-building` (`#e8c058`).
- **L-02** A landmark's shape stays whole. If a label does not fit, the label moves. (Akaden, 2026-12-20)
- **L-03** Decorations explain the place: trees, planters, plinths, why floor is not walked on.
- **L-04** Landmarks and decorations are plain solid lines and flat fills. No shading. (Akaden, 2026-12-17) No hatching. (Spalose, 2026-12-23)
- **L-05** Dashes appear only where this guide has them. (Akaden, 2026-12-17) A road in the open is a soft, solid, light band, the lightest shade of the map, without outline or dashes. (Spalose, 2026-12-23) Any single dashed line is `rm-s-trail`. (proposed, 2026-12-22)
  - Road: a filled shape on `decorations`, `rm-f-floor_built` (`#f1daa4`), the one floor class the decorator uses.
  - Roads that the community asks for come later, on top. A map without them is complete.
- **L-06** A stencil keeps its own size and is not turned.

## Labels

- **N-01** A name comes from the game map or the data, never from memory.
- **N-02** Places have labels. Enemies, chests and characters are markers in Remapster, not part of the drawing. (Spalose, 2026-12-23)
- **N-03** A label stands where the game map prints it, at that size. If it does not fit there, wrap it, take the next smaller type, or move it out with a leader. (Spalose, 2026-12-23)
- **N-05** Text lies between two horizontal grid lines, which run every 128 px from 64. (Akaden, 2026-12-17) Text turned on its side lies between two vertical ones.
- **N-06** A label crosses no wall, stays inside the frame (64 to 1984 px) and keeps 3 px from every line. It lies on water only if it names the water. (Spalose, 2026-12-23)
- **N-07** Streets and squares are named inside their shape, turned along a slanted street.
- **N-09** Labels have no halo. Sizes:
  - Dark: exit `rm-t-exit` (`#6e4523`, 42 px), place `rm-t-area` (`#6e4523`, 34 px), building `rm-t-building` (`#6e4523`, 34 px).
  - Light: region `rm-t-region` (`#977a54`, 30 px), water `rm-t-water` (`#977a54`, 30 px), door `rm-t-door` (`#977a54`, 28 px).

**Leaders**
- **N-10** A label where the game map prints it, or near its place, needs none. Near is up to about 40 px for a building or door, 80 for an exit, 100 for a place or region. (Spalose, 2026-12-23)
- **N-11** A leader may cross its own building, the edges of water and one line more: the room's outline or the street's edge. It never runs along a line, and two side by side keep 12 px apart. (Spalose, 2026-12-23) A shop's leader ends on that room's floor. (Akaden, 2026-12-19)

**Exits**
- **E-04** The label is the zone's name alone, with no second line such as "(Map #2)". (Akaden, 2026-12-22)
- **E-05** The arrow of an exit starts where the drawn road ends, and the label moves to fit. Exits to the same zone within 160 px of each other share one label. (Spalose, 2026-12-23)

## Shading

compose shades; the cartographer may set its three heights.

- **H-01** The floor's tone shows its height: the main floor is plain, higher floor lighter, lower floor darker. A map with little height hardly changes colour. (Akaden, 2026-12-16 and 2026-12-21) On flat floor the tone is even.
- **H-04** A raise under about 1 yalm has no tone of its own. (Akaden, 2026-12-17) Nor has a patch under 40 square yalms. (proposed, 2026-12-22)
- **H-05** Floor is never darker than water.
- **H-06** Shadow is only for places where walkable areas side by side differ clearly in height, never for furniture, clutter or buildings. It comes in addition to the tone. (proposed, 2026-12-23: the wording, the side it falls on and the size of the drop are not settled)
  - **Not built yet:** no such shadow is drawn. Add none by hand.

## Several maps of one zone

- **Z-01** One spelling for one place, one style for one kind of thing, one drawing for one landmark. Walls, water, heights and level of detail look as if one hand drew them.
- **Z-02** Floor belongs to one map. Only a strip at a passage is on both.

## Not built yet

These are planned, and no finished map has them. A map without them is complete.

- **P-01** the title banner, nation header, grid letters, compass, legend and small picture of the levels; the lettering for the names of seas; signs for warps and for the starting point of a battlefield; links to other maps
- **P-02** papers in other colours for [S] zones, Abyssea, Dynamis and Escha, painted backgrounds, and the torn or clean edge of the map
- **P-03** the darker natural ground with its soft inner edge (F-01), the shadow where floors differ in height (H-06), and the soft shadow under ink lines

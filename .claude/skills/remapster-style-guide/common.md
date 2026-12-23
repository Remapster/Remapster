# Common guide

Holds for every map. The words the rules use:

- **px**: of the finished map, which is 2048 px wide. **Yalm**: the game's unit of distance.
- **The game map**: the map the game itself shows. **The data**: the game's own 3D shapes and names.
- **Ids** such as W-05 name a criterion. One that stands in several files is split by type.
- **A name and a date**: that editor decided what stands before it, back to the last mark. `(proposed, ...)`: not decided yet. No mark after it: how the maps have been drawn so far. All count the same while you draw or review.
- **Under discussion**: the editors are still talking about it. Until they decide it holds as written, like every other rule.
- **Check**: the question to ask of a finished map. "Yes" means it is right.

## The aim

- **M-01** A map is the game map made better: its composition and hand-drawn look, with true shapes, and with the floor it leaves out. (Akaden, 2026-12-15)
  - Example: the game map shows a market square as a rough blob and leaves out the back alley. Ours has the square in the same place and the same style, in its real shape, and the alley too.
  - Check: does a player who knows the game map find their way at once, and see more?
- **M-02** It looks drawn by hand, not like a scan or a technical drawing. (Akaden, 2026-12-15) Simple shapes with few points, on whole px. (Akaden, 2026-12-17) Lines that meet share an end point.
  - Example: a quay is four straight strokes, not forty short ones that follow every stone.
  - Check: could a person have drawn each line in one stroke?
- **M-03** Shape and position are those of the game's data. What is shown, what is stressed and how it is drawn come from the game map. (Spalose, 2026-12-23)
  - Example: a fountain stands where it stands in the game, even if the game map has it a little to the left. That it is shown at all, and as two rings, comes from the game map.
  - Check: is everything where it really is, and does it look as on the game map?
- **M-04** The map is nearly one colour: ochre and brown. Only water, ponds, farms and gold buildings add another; snow and sand stay ochre, and so does lava. (Spalose, 2026-12-23)
  - Example: a snowfield and a desert have the same ochre ground. Snow is not white.
  - Paper `rm-f-paper` (`#edd08e`), ink `rm-f-ink` (`#432206`), farms and grass `rm-f-vegetation` (`#8dae7a`, 50 %).
  - Check: is every patch that is not ochre or brown water, a pond, a farm or a gold building?
- **M-05** Colours, widths and dashes come from the classes in `tokens.css`. A class is a named style, such as "built wall": it sets all three at once.
- **M-06** North is up, and light comes from the north-west.

## Walls

- **W-01** **Lines follow the ground.** Beside brick, tile or planks a wall is built and straight. Beside rock, sand, grass or snow it is natural and uneven. This goes by the ground at each place, whatever the map's type. (Akaden, 2026-12-17 and 2026-12-22)
  - Example: a harbour street has a straight edge along its paving, and an uneven one where the paving ends and the rocks begin.
  - Built: `rm-s-wall_built` (`#432206`, 3 px). Natural: `rm-s-wall` (`#432206`, 4 px).
  - Draw a natural wall as a plain line. compose, the program that puts the map together, gives it the uneven, hand-drawn edge.
  - Check: is each line straight beside laid ground and uneven beside natural ground?
- **W-04** Walls reach their corners and join. No wall crosses a way people walk.
  - Check: can you follow each way with a finger without crossing a line, and is there no gap at a corner?
- **W-05** Outside rooms, every cliff edge and every drop people cannot walk up, about 1 yalm, has a line, the ledge. Lower steps, kerbs, counters and posts have none. (Akaden, 2026-12-17) A low step that the game map draws may have one. (Spalose, 2026-12-23)
  - Example: a terrace you can jump down from but not climb back onto has a line along its edge. The kerb of a street has none.
  - Check: is there a line wherever a player cannot walk up, and none where they just step up?
- **W-07** Outlines are as simple as on the game map. Built walls run long and straight, a natural edge keeps its shape, and small nooks and jogs are left out. A nook or bump under 1.5 yalms deep or 2 yalms wide can go. (Spalose, 2026-12-23)
  - Example: a house front with a shallow window bay is one straight line. A cave wall keeps its big bends and loses its small dents.
  - Check: is each wall as simple as on the game map, with nothing missing that a player would notice?
- **W-08** A hole in the floor under 9 square yalms, such as round a post or planter, is no wall. Free-standing fences, stone walls and other thin things are left out when they are small. They are drawn when they are big, or when there are many and they change how a player walks through the zone. A sunken channel, such as a canal below street level, has one line along each long side, from end to end. (Spalose, 2026-12-23)
  - Example: one short garden fence is left out. Rows of stone walls that make a maze of a field are drawn.
  - Check: does every thin thing on the map change where a player walks, or is it big?

## Floor

- **F-01** The floor colour follows the ground: one for laid floor, one for natural ground. One map can have both. (Spalose, 2026-12-23)
  - Example: a paved village square has the laid colour, the meadow round it the natural one.
  - Laid: `rm-f-floor_built` (`#f1daa4`). Natural: `rm-f-floor_field` (`#f0d396`).
  - Natural ground is darker than the bare paper: darkest along its inner edge, `#e3bd73` at the wall, fading softly over about 80 to 100 px to about `#eac883`. The land outside stays bare paper. It is to look like a shallow bowl in the paper, as on the hand-drawn map of Rolanberry Fields. (Spalose, 2026-12-23) **Not built yet:** the class still has its lighter colour. Use the class, and add no darker edge by hand.
  - Check: does the colour change where the paving ends, and only there?
- **F-02** Small floor nobody walks on is floor, as under a fountain or behind a counter. (Akaden, 2026-12-15) So is the floor under a planter. Every floor people can walk on shows.
  - Check: is every spot a player can walk on coloured as floor, with no hole under a fountain?
- **F-03** A whole part of a map that players cannot reach is drawn too, unless a remark leaves it out. (Spalose, 2026-12-23)
  - Example: a closed-off courtyard with a floor of its own is on the map, though no way leads in.
- **F-04** Where the game's data has no floor, none is drawn, except the short way past an exit or passage. Where floor begins that the game gives no map, the map ends, and that is no gap. (Spalose, 2026-12-23)
  - Example: a corridor leads on into a hall that no game map shows. The corridor ends there, open.
  - Check: does every coloured floor exist in the game?
- **F-05** Not floor: carts, crates, canopy tops, roof ornaments, hilltops nobody can reach, and the decks and cabins of ships and airships that lie at a quay. Where the ship itself is the map, its deck is floor. (Spalose, 2026-12-23; ships at a quay: Akaden, 2026-12-16 and 2026-12-20)
  - Example: a ship moored in a city's harbour is an outline on the water, without floor colour. On the map of a ferry ride, the deck is where you walk, so it is floor.
  - Check: is each thing with floor colour a place where players walk on this map?
- **F-06** What the game map draws stays, such as fountains, towers, bridges and stairways that leave the zone, as long as it hides no floor people walk on. That holds for a bridge nobody reaches as well.
  - Check: is everything the game map draws there, and all floor still visible?
- **F-07** A bridge is plain floor on the upper level, with solid edges. What lies below runs on under it, its walls dashed. A whole level above another is drawn the same way. (Spalose, 2026-12-23)
  - Example: a street crosses over a canal walk. The street's edges are solid; the walls of the canal walk are dashed where the street covers them.
  - Check: can you tell which way is on top, and follow the lower one through?
- **F-08** No stairs and no treads, the lines of single steps. (Akaden, 2026-12-19) A change of height without a wall is plain floor.
  - Example: a wide flight of steps up to a temple is plain floor between its two walls.

## Rooms

- **R-01** A room is a place people enter and leave by its own door, so floor behind a door is a room. If people walk through it to get on, or the game map draws it as street, it is street: floor with walls. (Spalose, 2026-12-23)
  - Example: a bakery with one door is a room. A gatehouse you pass through to reach the next street is street.
  - Check: do players turn round in every room, and pass through none?
- **R-03** The opening is the door: there are no door symbols. (Akaden, 2026-12-19) A room has one thin outline, open at each door, as wide as the door, and nowhere else.
  - `rm-s-detail` (`#7e522e`, 1.5 px).
  - Check: does each room have one gap per door, and nothing drawn in the gap?
- **R-04** Rooms one above the other each have their own outline, even where the lines cross. (Akaden, 2026-12-19)
  - Example: a shop has a cellar that reaches out under the street. Both outlines are whole.
- **R-05** The cartographer, who draws walls and floors, leaves rooms empty. The decorator, who draws the rest, adds something where it helps; counters are optional and have no shading. (Akaden, 2026-12-17)

## Exits, passages and covered ways

An exit leads to another zone. A passage leads to another map of the same zone. A covered way stays on its map.

- **E-01** The wall is open at every exit and passage, and where the floor ends at the edge of the data. Exits, stairways, ramps and passages line up on both maps, and both sides are open.
  - Check: is the wall open wherever a player leaves the map, and in the same place on the other map?
- **E-02** The way past an exit or passage is drawn as far as the game map draws it; where it draws none, a short piece of at least 32 px is enough. It is faint, with thin sides, and fades out at its open end. (Spalose, 2026-12-23)
  - Example: beyond a city gate a piece of the road goes on, paler than the street, and fades into the paper.
  - compose makes it faint, gives it its sides and fades the end. Draw only its floor.
  - Check: does a short, pale way lead on from each opening?
- **E-04** A drawing never says which map a passage leads to. (Akaden, 2026-12-22)
- **E-08** **A covered way**, a tunnel or passage the game map does not show openly, has the colour of the land and two parallel dashed lines as its sides. (Akaden, 2026-12-23, after Spalose) Its mouths, the two ends where you go in and out, are open, with no line across. It counts as floor.
  - Example: a tunnel leads through a hill from one meadow to the next. Two dashed lines cross the bare paper between them.
  - Floor: `rm-f-paper` (`#edd08e`). Each side: `rm-s-trail` (`#7e522e`, 60 %, 2 px, dashes 7 and gaps 5).
  - Two such lines side by side mean a covered way and nothing else. The walls below a bridge (F-07) are dashed too, but in the dark ink of a wall.
  - Check: is every pair of thin dashed lines a covered way, open at both ends?
- **E-09** A drop or gate that works one way only is a red line with a small triangle.
  - Example: a ledge you jump down from into the next cave, with no way back up.
  - Line: `rm-s-decoration rm-c-one_way` (`#9c2f2a`, 2 px). Triangle: `rm-f-one_way` (`#9c2f2a`).
- **E-10** A lift is a plain platform with the label "Elevator". (Spalose, 2026-12-23)

## Water

- **S-01** Water lies under the floor and stops at it. (Akaden, 2026-12-16) It is drawn where the game map shows it, inside the water of the data, up to or under its shore line.
  - Example: a wooden pier runs out over the harbour. The pier has its floor colour, and no water shows through.
  - Check: is there no water on any floor, and no bare strip between water and shore?
- **S-02** Islets that only the game map has are drawn, though the data shows open water there. (Akaden, 2026-12-21)
- **S-03** Sea, lakes and rivers have one colour, in a city too. Ponds and springs have a greener one. There is no third. (Spalose, 2026-12-23) A plain wash, an even see-through colour, with no ripples.
  - Example: the canal through a town has the colour of the sea outside its harbour. The fountain pond in its park is greener.
  - Sea, lakes, rivers: `rm-f-water` (`#8f8c62`, 50 %). Ponds, springs: `rm-f-pond` (`#879a52`, 50 %).
  - `rm-f-water_city`, a lighter wash on finished city maps, is no longer used for new ones. `measure.py water` still picks it in a city: give it `--class rm-f-water`.
  - Check: is all water that is no pond the same colour?
- **S-04** The shore has a line where ground meets water. Ponds and basins inside the floor have a thin edge; open sea has none. (Spalose, 2026-12-23)
  - Example: a beach has the uneven line of a natural wall. A garden pond has a thinner line all round. Out at sea the water just fades.
  - Edge: `rm-s-water_edge` (`#432206`, 60 %, 2 px).
  - The cartographer outlines the shore. The decorator draws the water, and the edges of ponds and basins.
  - Check: is there a line wherever ground meets water, and none in open water?
- **S-05** Open sea reaches only a little way out, and compose fades it. It ends without a fade where floor or a drawn line is within 8 px. No paper-coloured shape lies over the fade.

## Landmarks and decorations

A landmark is a thing people find their way by, such as a fountain. A decoration explains or enlivens a place, such as a tree. A stencil is a ready-made symbol.

- **L-01** Every landmark of the game map is there, drawn as the game map draws it: outline and inner shapes, and gold only where it fills. (Akaden, 2026-12-20) Where that is unclear, outline only. (Spalose, 2026-12-23)
  - Example: the game map draws a tower as two empty rings, so ours is two rings. It fills a palace with gold, so ours is gold.
  - Outline: `rm-s-building` (`#432206`, 3 px). Gold: `rm-f-building` (`#e8c058`).
  - Check: is each landmark of the game map there, and gold only where it is filled there?
- **L-02** A landmark's shape stays whole. If a label does not fit, the label moves. (Akaden, 2026-12-20)
- **L-03** Decorations explain the place: trees, planters, plinths, why floor is not walked on.
  - Example: a round gap in a square makes sense once a tree stands in it.
- **L-04** Landmarks and decorations are plain solid lines and flat fills. No shading. (Akaden, 2026-12-17) No hatching, which is shading with many fine lines side by side. (Spalose, 2026-12-23)
  - Example: a pyramid roof is its outline, its four edges and one gold.
  - Check: does each thing have one even colour inside plain lines?
- **L-05** Dashes appear only where this guide has them. (Akaden, 2026-12-17) A road in the open is a soft, solid, light band, the lightest shade of the map, without outline or dashes. (Spalose, 2026-12-23) Any single dashed line is `rm-s-trail`. (proposed, 2026-12-22)
  - Example: the road across Rolanberry Fields is a pale ribbon on darker ground.
  - Road: a filled shape on `decorations`, `rm-f-floor_built` (`#f1daa4`), the one floor class the decorator uses.
  - Roads that the community asks for come later, on top. A map without them is complete.
  - Check: is each road a pale band, with no line along it?
- **L-06** A stencil keeps its own size and is not turned.

## Labels

- **N-01** A name comes from the game map or the data, never from memory.
- **N-02** Places have labels. Enemies, chests and characters are markers in Remapster, not part of the drawing. (Spalose, 2026-12-23)
  - Example: "Market Square" is on the map. The merchant who stands there is not.
- **N-03** A label stands where the game map prints it, at that size. If it does not fit there, wrap it, take the next smaller type, or move it out with a leader. (Spalose, 2026-12-23)
  - A leader is the thin line from a label to its place. To wrap is to break the name into two lines.
  - Check: is each name where the game map has it, or tied to its place by a leader?
- **N-05** Text lies between two horizontal grid lines, which run every 128 px from 64. (Akaden, 2026-12-17) Text turned on its side lies between two vertical ones.
  - Check: does no grid line run through a name?
- **N-06** A label crosses no wall, stays inside the frame (64 to 1984 px) and keeps 3 px from every line. It lies on water only if it names the water. (Spalose, 2026-12-23)
  - Example: "Mill Pond" lies on the pond. The name of the mill beside it does not.
  - Check: is every name free of lines, and dry unless it names water?
- **N-07** Streets and squares are named inside their shape, turned along a slanted street.
- **N-09** Labels have no halo, the pale glow some maps put round their lettering. Sizes:
  - Dark: exit `rm-t-exit` (`#6e4523`, 42 px), place `rm-t-area` (`#6e4523`, 34 px), building `rm-t-building` (`#6e4523`, 34 px).
  - Light: region `rm-t-region` (`#977a54`, 30 px), water `rm-t-water` (`#977a54`, 30 px), door `rm-t-door` (`#977a54`, 28 px).

**Leaders**
- **N-10** A label where the game map prints it, or near its place, needs none. Near is up to about 40 px for a building or door, 80 for an exit, 100 for a place or region. (Spalose, 2026-12-23)
  - Example: "Bakery" right beside its house needs no line. Three houses away it does.
  - Check: is it clear without guessing what each name belongs to?
- **N-11** A leader may cross its own building, the edges of water and one line more: the room's outline or the street's edge. It never runs along a line, and two side by side keep 12 px apart. (Spalose, 2026-12-23) A shop's leader ends on that room's floor. (Akaden, 2026-12-19)
  - Example: the leader of a shop crosses the shop's front wall and ends inside. It does not cross the house next door.
  - Check: does each leader end at its place, crossing at most one line besides its own building and the edges of water?

**Exits**
- **E-04** The label is the zone's name alone, with no second line such as "(Map #2)". (Akaden, 2026-12-22)
- **E-05** The arrow of an exit starts where the drawn road ends, and the label moves to fit. Exits to the same zone within 160 px of each other share one label. (Spalose, 2026-12-23)
  - Example: two gates side by side both lead to the same field. One name serves both.
  - Check: does each arrow go on from the end of its road, and does no name stand twice side by side?

## Shading

compose shades; the cartographer may set its three heights: the lowest, the main floor and the highest.

- **H-01** The floor's tone shows its height: the main floor is plain, higher floor lighter, lower floor darker. A map with little height hardly changes colour. (Akaden, 2026-12-16 and 2026-12-21) On flat floor the tone is even.
  - The main floor is the one most of the map stands on, such as a town's streets.
  - Check: is each higher place lighter than the lower one, and flat floor all one shade?
- **H-04** A raise under about 1 yalm has no tone of its own. (Akaden, 2026-12-17) Nor has a patch under 40 square yalms. (proposed, 2026-12-22)
  - Example: a knee-high stage on a square has the square's colour, and so has a small lookout above it.
- **H-05** Floor is never darker than water.
  - Example: the lowest walk beside a canal is still lighter than the canal.
- **H-06** Every drop has a soft shadow on the lower ground, along its foot: along cliffs in the open as well as in cities and dungeons. Its strength follows the height. A drop of about a player's height or less has half the strength of the strongest, which is that of the shadows on Spalose's hand-drawn maps. Furniture, clutter and buildings have none. (Spalose, 2026-12-23)
  - It is a duller colour than the inner edge of natural ground (F-01), and multiplies: what lies under it shows through, darker. It comes in addition to the height tone.
  - Example: below a high cliff the meadow is clearly darker along the rock. At the foot of a low terrace the shadow is half as strong. A counter in a shop has none.
  - **Not built yet:** no such shadow is drawn. Add none by hand.
  - Check: is the shadow always on the lower side of a drop, and stronger under a higher one?

## Several maps of one zone

- **Z-01** One spelling for one place, one style for one kind of thing, one drawing for one landmark. Walls, water, heights and level of detail look as if one hand drew them.
  - Example: a tower that stands on two maps of a castle looks the same on both.
  - Check: laid side by side, could the maps be sheets of one book?
- **Z-02** Floor belongs to one map. Only a strip at a passage is on both.

## Not built yet

These are planned, and no finished map has them. A map without them is complete.

- **P-01** the title banner, nation header, grid letters, compass, legend and small picture of the levels; the lettering for the names of seas; signs for warps and for the starting point of a battlefield; links to other maps
- **P-02** papers in other colours for [S] zones, Abyssea, Dynamis and Escha, painted backgrounds, and the torn or clean edge of the map
- **P-03** the darker natural ground with its soft inner edge (F-01), the shadow where floors differ in height (H-06), and the soft shadow under ink lines

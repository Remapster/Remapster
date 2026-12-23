# Jugner Forest 104/0, cartographer, round r0

There were no remarks and no findings.

**How it was drawn.** The cliff line is measured from the height map: it runs where walkable ground turns steeper than about 38 degrees, smoothed and then simplified. Where it runs along a traced line it carries that line's id, so most of those count as moved. 278 of the 372 traced lines are left out. They are mostly second lines of the same cliff, edges of the terrain behind it, and strokes on the rock. They were not each looked at one by one.

**Drawn by choice**
- The land north of the lake is drawn as floor and closed at the north after the game map. No path reaches it.
- Three rows of fallen rocks beside the lake are wall lines, because the walkable data stops at them. They cut off the valley of the exit to King Ranperre's Tomb.
- The three terraces have ledges with open ends, where the data lets people up.
- The banks beside the sunken paths are short free lines. The game map does not draw them.
- The four tunnels are covered ways. Past each exit the way beyond goes as far as the game map draws it, or a short piece where it draws none.
- The white ridge south-east of the pond stands free; the others are part of the cliffs.

**Left out**
- Mushrooms, posts and small rocks, the watchtower, and the floor beyond the exits to La Theine Plateau and Batallia Downs past the end of the game map's road.
- Steps of about 1.5 to 1.8 yalms at the feet of the small hills: the hill's outline stands a few px inside them.

**Checks**
- `svgq reach` reports the exit to King Ranperre's Tomb and the north shore as cut off (the rocks), and the islet and the outpost house as islands. All four are meant.
- `svgq lint` reports 40 loose ends: the open ends of terraces and banks.
- `measure drops` still lists many drops, most of them on the cliff faces. 42 groups of low steps lie on the drawn floor more than 5 px from a line.

**Unsure**
- Whether the terraces can be climbed at their open ends: the steps there are about 1.5 yalms, at the limit of the data.
- What the south tunnel is for.
- Whether the short banks help or only add noise.
- The game map may sit a little off the data. By eye it fits well.

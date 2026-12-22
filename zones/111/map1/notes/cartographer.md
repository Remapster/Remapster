# Beaucidine Glacier, map 1: round 1

There were no notes and no findings.

## How it was drawn
- `scratch/make.py` and `scratch/emit.py` build the whole of `out/drawing.svg`. Running `emit.py` again overwrites it.
- The outer edge is the edge of the walkable floor, with small gaps closed and the line simplified.
- The cliffs between terraces are lines of equal height near the top of each cliff, kept where the ground is steep. This closes the gaps in the traced lines (`ledge-gaps`) and leaves the six real ramps open.
- A line that follows a traced line keeps its id. Other traced lines it took in are in `data-joined`.
- Traced lines left out: the stepped edge of the terrain model, short strokes on open snow, boulders, tower feet and buttresses.

## Moved or left out on purpose
- The tunnels to Ranguemont Pass and Batallia Downs are 2 px wider on each side; the ramps are up to 3 px wider.
- The Fei'Yin gate is ruled straight, and its tunnel runs about 8 px past what the pictures show.
- Boulders, ice posts and the fangs before the gate are left out.
- The plateaus outside the walkable area are left out, though the game map draws their edges.
- `floor.0.0d1b3b63` is left out: it is a plateau cut off by the frame. The ledge `floor.0.af7ae74e` and the basin behind the gate, `floor.0.0ae6ce22`, are drawn. The other pieces in that table are strips on cliffs and small tops.

## Reports
- lint: 18 loose ends. 12 are the ramps; 6 are the far ends of the ways to Xarcabard, Ranguemont Pass and Batallia Downs.
- drops: thousands are listed, most on the plateaus outside. Over the walkable floor I went through those over 5 yalms long, away from towers and pits: boulders, or cliffs whose line lies a little to the side.
- reach: all 10 exits are reached. It does not list the closed ledge at (917,1262) as an island; `scratch/islands.py` shows that it is one.

## Unsure
- Whether the outer plateau edges should be drawn, as the game map does.
- Whether the way past z332 to Xarcabard starts at x 822. The brief puts the zone line there, about 118 px before the road ends.
- Whether the dashed stairways help, or the tower landmarks are enough.

## Tool fault
`xi crop` fails on every texture type here (texture, walls, walkable, texture-overlay): it looks for `texturemap.glacier.webp`, but the texture is in tiles. I used `scratch/xi_tiled.py`, which imports the placed `ximap.py` and corrects only the file it takes the date from. The placed file is unchanged.

import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: the canyon, its rocks, the dry channel with its four land bridges, both covered ways and all four exits fit the data and the game map, and every way is open. The Crag of Mea and every name are there. What is left: the pale road is lost between the ledges of the channel, which is for compose, and a few mountain feet touch or cross a wall."
d['new']=[
{"role":"compose","cell":"G-5/b3","box":[838,588,992,1052],"ids":["road-a","road-b","road-c","road-d","road-e"],"severity":"medium","category":"readability","title":"The road goes dark between the ledges of the channel",
"text":"The game map shows one bright road from about (845, 585) to (975, 1135), its best guide through the canyon. On the finished map it shows only in the open stretches, such as (960, 730) and (885, 920), and between the ledges it is darker than the ground beside it, so it breaks into pieces. The road shapes are there in their whole length: in map.svg the tone and the shadow of the drops lie over them. L-05 has a road stay the lightest shade where it is. Right is a light band that runs on between the ledges, with the shadow of the drops kept off the road or weaker on it. Also in: G-6, H-6, H-7, G-7, G-8."},
{"role":"decorator","cell":"H-11/c1","box":[755,714,1056,1394],"ids":["pass-north-11","rock-northwest-1","rock-northwest-2","pass-west-4","pass-north-9"],"severity":"low","category":"design","title":"Mountain feet lie on walls",
"text":"The right foot of pass-north-11 crosses the wall of its rock at about (1049, 1374) and its tip ends at the edge of the way. The left foot of rock-northwest-1 lies over the wall at about (759, 747), and its right foot crosses the left foot of rock-northwest-2 at about (787, 743). The right foot of pass-west-4 at (907, 1387) and the left foot of pass-north-9 at (951, 1389) touch their walls. Right is clear paper of a few px between a foot and the wall or the next mountain. Move pass-north-11 about 6 px west, pass-west-4 about 4 px west and pass-north-9 about 4 px east. The rock of the other two is narrow: move rock-northwest-1 about 5 px east and rock-northwest-2 east as far as its wall allows, or make both 5 to 10 % smaller. Keep all five. Also in: F-6, G-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Tahrongi Canyon (117/0)

The map is in good order: no wall crosses a way, all four exits are reached, and every label is clear. Two findings: one for compose (the road is lost between the ledges of the channel), one low one for the decorator (mountain feet on walls).

## Unsure of

- **The Crag of Mea is taller than on the game map**, about 205 px against 130, with the same parts. The decorator stretched it north so that it covers the real spine and corner feet. I let it stand: the place is the data's, and it is known at once. An editor may prefer the proportions of the game map; the outline of the spine would then show beside it.
- **The road in the channel**: the style guide wants a road the lightest shade where it is, and also a shadow at the foot of every drop. In a channel 8 to 12 px wide the two meet, and it does not say which goes first. That is for the editors.

## Looked at and left

- The 12 loose ends lint lists are the free ends of the channel's ledges, where the banks get gentle and people get in and out.
- The drops with no line that I looked at are trees, the Crag's own edges under its shape, and uneven open ground. I looked at the tallest and at the cells' pictures, not at each of the 2683 lines.
- The leader of the Crag is listed as ending on no drawn floor: it ends inside the Crag, the thing it names.
- decor-check lists the road on the ledges and the Crag on its foot: both are meant.
- `gone.md`: the road's old edge lines are now a light band, as the style guide has it. The mountains of the pass and the Crag's inner lines are there, at other spots.
- The two findings of the earlier run do not hold for this drawing at the spots they name. The arrow to the Maze of Shakrami now starts beyond the open end of its way.
""")

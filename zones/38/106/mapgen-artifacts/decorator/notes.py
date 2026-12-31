import json
H=[
("no-wood",[355,545,1695,1503],"Remark wood-round-the-arena: the data shows no wood round any of the four areas. In the 3D view from outside, from four sides each, the rims are bare grass edges over open air, and unseen walls stop people there. So no wood is drawn. The plates of ground overhead look like tree crowns from below, but are scenery."),
("no-labels",[355,545,1695,1503],"labels.json is empty on purpose: there is no game map, exits.json has no exit, and the data names no place. The way out at (640, 736) opens on the west platform after the fight and has no zone line, so it has no label or arrow."),
("windmill-drawing",[535,755,580,812],"There is no windmill stencil. The three windmills are drawn by hand from the front, all alike, to go with the tower stencil. They are larger than their bases, which are 20 px wide."),
("north-columns",[890,605,1145,860],"The small squares in the North Area are tall broken pillars that stand on the floor. The texture map hardly shows them. Their places come from the 3D view and are good to about 5 px."),
("trees-moved",[643,1121,1119,1503],"Tree, tower and rock symbols are larger than the real things, so some stand up to 19 px from their true place to keep clear of each other. Two pairs of dead trees about 10 px apart, at (580, 794) with (590, 791) and at (1605, 1240) with (1617, 1237), are one symbol each, and so are the two at (805, 1384) and (806, 1400). The tips of a few trees reach over the rim; their feet stand on the floor."),
]
json.dump([{"id":i,"for":["reviewer"],"text":t,"applies_to":{"box":b}} for i,b,t in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Apollyon, map 38/106: decorator, r1

## The remark
- **wood-round-the-arena**: nothing to do. I looked at each of the four areas in the 3D view from four sides. No wood stands on or round any rim: the ground ends in a grass edge over open air, and unseen walls stop people there.

## Findings of r1
- **F001**: fixed. The north-west windmill stands 10 px farther south, clear of the rim.
- **F002**: fixed. The tree stands 10 px west and 15 px south of its old place, the rock 9 px east.
- **F003**: fixed. The four platforms have no outline any more.

## What I drew
- Three windmills (one west, two east), drawn by hand and all alike.
- Five round towers, with the tower stencil: one west, three south, one east.
- The four broken pillars of each stone platform, all alike. The platform itself is the laid floor, with no outline (W-05).
- Fourteen broken pillars in the North Area, as small squares.
- The ten larger rocks the cartographer listed, and the dead trees that stand on the floor.
- No water and no stairs: the data has none. No red arrows: `stops.geojson` has no drop.
- No labels: no game map, no exit in the data, and no named place.

## What I am unsure of
- The windmill is my own drawing. A stencil could replace it.
- The North pillars are placed from the 3D view, good to about 5 px. The one at (1102, 645) was seen from few sides.
- The symbols are larger than the real things. Some are moved by up to 19 px, and three close pairs of trees are one tree each.
- The scaffolds, crates, barrels, leaves, bushes and smaller rocks are left out, to keep the map plain.
- The cartographer's question about the hole at K-8, sky or dark, is still open for the editor.
""")

json.dump([
{"id":"F001","reply":"fixed","text":"The whole windmill stands 10 px farther south, its shape unchanged and like the other two. Its foot is at y 1050, and floor shows between the arm's tip and the rim.","changed":["east-windmill-1","east-windmill-1-door"]+[f"east-windmill-1-{k}-{i}" for i in range(1,5) for k in ("sail","arm")]},
{"id":"F002","reply":"fixed","text":"south-tree-1 stands 10 px farther west and 15 px farther south, and south-rock-1 9 px farther east: at 6 px a branch tip of south-tree-2 still touched it. south-tree-2 stays.","changed":["south-tree-1","south-rock-1"]},
{"id":"F003","reply":"fixed","text":"The four outlines are gone. The laid floor and the four pillars of each platform stay as they were.","changed":["north-platform","west-platform","south-platform","east-platform"]}],open('out/replies.json','w'),indent=1)

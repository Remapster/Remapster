import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and easy to read. The great tree's trunk now has its outline and the pond's edge is curved and at full width; both changes left the walls and ways as they were. Only the question to the editors is open: whether people can climb the falls in the north, west and east passages."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Nothing has changed in the three passages, and no file here says whether people can climb the falls. It waits for an editor's answer."},
{"id":"F002","status":"fixed","why":"wall-t6e6ae is one closed natural line along the trunk's foot in the texture and height maps. Paper shows inside, the symbol stands in it and touches no line, and a strip of floor stays all round."},
{"id":"F003","status":"fixed","why":"All five shore lines are soft curves and show at their full width, and the pond's fill follows them. They end at the wall corners and leave the three passages open. Map 153/1 is not in this folder, so I judged by the finding's words and S-04, not side by side."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 153/2 (The Boyahda Tree), after the zone review

I looked at all 31 cells this review needs. F002 (the trunk's outline) and F003 (the pond's edge) are fixed. There is no new finding. F001 stays open for the editors.

## What I am unsure of

- **F001, the falls in the north, west and east passages.** The ground drops about 12 yalms there and the map does not show it. The walkable floor breaks off on the slope, but the markers `map_from_b`, `map_from_c` and `map_from_f` may mean that people arrive that way. Somebody who knows the zone has to say.
- **F003, the match with map 153/1.** That map is not in this folder. The edge is now as the finding describes it, but I could not compare the two side by side.
- **Wading.** The northeast floor, the tree's island and the three passages are reached only through the water. That it can be waded is assumed, not proved.

## Seen and not raised

- The floor's edge under the pond's curves is still made of straight pieces. At G-8/b4 to c4 a sliver of paper about 1 px wide shows between floor-3 and the line. It is seen only at zoom 16.

## Checks

- lint, doors, labels, leaders and decor-check: nothing to look at.
- reach: two islands, the northeast floor and the tree's island, both explained by the water.
- drops: 73 spots with no line, one fewer than before: the trunk's foot now has its line. The others were measured in the last review: the foot of the rock along drawn walls, the shore, or floor past the exit.
""")

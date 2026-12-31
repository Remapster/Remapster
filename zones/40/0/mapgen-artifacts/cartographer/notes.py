import json
p='out/drawing.svg'; s=open(p).read()
a='L764,737 L759,738 L755,741'; assert s.count(a)==2
open(p,'w').write(s.replace(a,'L764,736 L759,737 L755,741'))
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('k6-cave-blind','f6-new-rocks','f6-tunnel-closed')]
def add(i,b,t): h.append({'id':i,'for':['decorator','reviewer'],'text':t,'applies_to':{'box':b}})
add('f6-tunnel-shut',[700,664,790,752],"Places 3 and 6, remarks f6-tunnel-shut and gone-exit-f6: the tunnel is gone from the drawing, floor and dashed sides, with nothing in its place. An unseen wall stands across its mouth, so the cliff now runs on over it, wall-2 from (755,741) to (770,736), where it meets wall-tb8434. The 3D view still shows an open mouth, as that wall is not drawn in the game. The loose rock wall-62 stays, close in front of the line. Nothing belongs behind it: no decoration, name or arrow. No exit label. This replaces what earlier handoffs said of the tunnel and the rocks.")
add('k6-cave-shut',[1364,768,1404,828],"Places 2 and 9, remark k6-cave-shut: the covered way under the headland is gone, floor and dashed sides, with nothing in its place. An unseen wall closes the cave. The cliff wall-t040ba.1 now runs on from (1378,816) round a small corner to the coast line at (1391,807). The corner, about 6 by 8 px, is beach that people can walk on: it is meant. The floor north of the line is the top of the headland. The 3D view still shows an open cave. No exit label. This replaces what earlier handoffs said of the cave.")
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report: 40/0, Dynamis - Buburimu, r0

The map is an alternate of 118/0. This round carries out two new remarks, at F-6 and K-6. Nothing else in the drawing changed.

| remark | what I did |
|---|---|
| f6-tunnel-shut, gone-exit-f6 | Took out the whole tunnel, floor and dashed sides. The cliff now closes its mouth with a natural wall from (755,741) to (770,736), and the floor ends along it. The loose rock stays in front. |
| k6-cave-shut | Took out the covered way, floor and dashed sides. The cliff now runs on from (1378,816) round the small corner to the coast line at (1391,807). The beach before it stays floor. |
| gone-exit-d7 | Unchanged: closed at the new rocks, at about (559,853). |
| gone-exit-i9 | Unchanged: closed along the plank fence, at y 1104. |

At both places `stops.geojson` has an unseen wall across the mouth, as the remarks say.

At F-6 the middle of the line lies 1 px north of the points in the remark, at (759,737) and (764,736), so that it does not touch the loose rock.

## Unsure

- F-6: the data has some walkable ground up to about 8 px north of the new line, among rough rock before the unseen wall. The line follows the remark and leaves it out.
- I-9, from the last run: the fence is not in the table of differences, and the marker `dynamis_threshold` at (1142,1110) lies about 6 px behind the wall. It is set by hand and not exact. If players arrive south of the fence, the closing is wrong; an editor who knows the event can settle it.

## Checks

I looked at the composed map whole, and at F-6 and K-6 enlarged. `svgq finish` finds no loose end and no cut-off floor that the original does not have too. It lists 16 short drops beside walked floor with no line, the tallest 1.3 yalm. One, 1.1 yalm high and 1.7 yalm long, is at F-6 (761,741), in the rough ground at the foot of the cliff; it is too short to draw. I did not work through the others, as the drawing outside the table is approved.
""")

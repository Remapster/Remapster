import json
p='out/handoff.json'; h=json.load(open(p)); by={e['id']:e for e in h}
by['lower-floor-nw']['text']="The window side of the hall, a low terrace, lies 4.5 yalms under the rest. Nobody gets there: an unseen wall stands on the edge (stops.geojson, and tried in the game on 2026-12-27). Its outer walls wall-t9fa99.2, wall-td132f.2 and wall-101 are pale on purpose (data-unreached, remark ticket-2026-12-31, F-03). The ledge with the round balcony, which the game map leaves out, the hall's walls and the floor stay full. No arrow belongs here."
by['lower-floor-se']['text']="As lower-floor-nw, for the south-east hall, which is the same hall turned. Pale here: wall-t9222a.2, wall-te9fc1.2 and wall-201."
by['window-curve']['text']="The curved wall is the row of arches, drawn as one line as on the game map, and pale (see lower-floor-nw). The strip with a parapet outside it is another one and is left out: the data does not count it as reached and the game map ends at the arches."
by['pillars']['text']+=" They keep full lines: remark ticket-2026-12-31 makes only the outer walls of the terrace pale."
h.append({"id":"pale-joins","for":["reviewer"],"text":"At (949, 892), (843, 892), (1156, 1099) and (1156, 1205), where a pale wall starts at the ledge, compose lets the full line stick out about 2 px into the pale one. It comes from compose's corner join, not from the drawing, and shows only when enlarged.","applies_to":{"box":[840,889,952,897]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Report, map 72/12, round r0

## Remark
- ticket-2026-12-31, followed: the outer walls of the two low terraces are pale (`data-unreached="1"`).
  - North-west: wall-t9fa99.2, wall-td132f.2 and the curve wall-101.
  - South-east: wall-t9222a.2, wall-te9fc1.2 and the curve wall-201.
- Four traced lines ran round the hall and the terrace in one piece. Each is cut in two where it meets the ledge; the part round the hall ends in `.1` and keeps its full line. No point moved.
- The ledges, the walls of the halls, the floor and everything else are as they were. No arrow is asked for.

## Unsure
- The two columns on each terrace keep full lines, because the remark names the outer walls only. F-03 by itself would make each wall of such a part pale. I cannot see from here how the other maps of the zone have them; they should be alike (Z-01).
- Where a pale wall starts at the ledge, compose lets the full line stick out about 2 px. It shows only when enlarged.

## Checks
- Preview looked at: both halls, and the whole map.
- `svgq lint`: nothing found. `svgq reach`: only the four places the handoff says are meant.
- `svgq doors`: no line across any door, as before. `svgq drops`: no drop over 1 yalm beside walked floor without a line near it, but for five with a line just off.
""")

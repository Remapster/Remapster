import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four open findings are fixed and the changes brought no new fault. The circuit reads at once and matches the game map and the data; nothing is left to correct."
d['new']=[]
d['changes']=[
 {"id":"F001","status":"fixed","why":"wall-4 ends at the mouth at 1249,885, straight across from the end of wall-3, and the dashed wall-1 starts there."},
 {"id":"F002","status":"fixed","why":"wall-7 runs in one plain line from 1055,1232 to the gold building; the kink is gone."},
 {"id":"F003","status":"fixed","why":"wall-61 is out: no tail is left under the headland, wall-4 closes it, and the water fades before that corner."},
 {"id":"F004","status":"fixed","why":"All five passages, floor-6 to floor-10, now have solid sides that fade at the open end, and their doors stay open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 70/7 (Chocobo Circuit)

All 38 cells looked at. F001 to F004 are fixed. No new finding.

## Unsure

- **F004.** I see this map only. The five passages are solid here now; that they match 70/1 rests on the zone review's words.
- **Pits.** Marked as holes (W-11) because the data has walkable floor at the bottom. If the editors want them to read as "no way on", the pit mark (W-12) is the other choice.
- **Track edges.** L-05 gives a road no outline; the two brown edges and the finish line follow the game map (L-01). I left them.
- **South-west field.** Open to the south on the game map, closed here: rock closes it in 3D and there is no exit.
- **Drops.** The tool still lists over 1100 places with no line. In the last review I followed up the tall ones by the lists and pictures, not one by one.
- **lint** lists one loose end, wall-60 at 482,595. It is meant: the lake fades out there.
""")

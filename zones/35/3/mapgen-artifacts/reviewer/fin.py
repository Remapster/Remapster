import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both wanted changes are in the finished map: the six light shafts have the colour of the land outside, and the ten balconies have no arrows and keep their ledges whole. Every doorway is open and nothing new is wrong. Three low findings stay open: two on how lines end, and one on the machines, which nobody has compared with 35/2."
d['remarks']={"cartographer:light-shafts-not-brown":"followed","decorator:no-drop-balconies":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Not changed: the slanted walls still run past the corridor walls as small dark points at (935, 569) and (935, 583), and at the like places in all five wings."},
{"id":"F002","status":"open","why":"Not changed: the lower ends of the ramp sides, such as ledge-23 and ledge-24 at x 966, are still cut off square in the open, at both ramps of every wing."},
{"id":"F005","status":"withdrawn","why":"Settled by Akaden and remark no-drop-balconies: nobody can drop here. All ten arrows are gone from the finished map and the ten ledges run without a gap. stops.geojson also has an unseen wall along the edge of each of the ten."},
{"id":"F006","status":"open","why":"The machines are as at the last review: one ring with three legs each, open towards its arm. Still to do is the comparison with the drawing of 35/2, which is in neither the decorator's folder nor this one. The ring's ends still run about 2 px past the front legs as small hooks, and at (1024, 1088) ring and platform edge still read as one thick band."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 35/3, The Garden of Ru'Hmet, regeneration ticket #517

All 44 drawn cells looked at. Both new remarks are followed, and there are no new findings. F001, F002 and F006 stay open, all low. F005 stays withdrawn.

## The wanted changes

- **light-shafts-not-brown:** no line has a pit or hole mark any more. All six shafts keep their closed line and show the plain colour of the land outside, with no tone. This replaces the brown that F003 had asked for. The bridge and the platform in the middle building are still floor.
- **no-drop-balconies:** all ten arrows are gone. The ledges are whole.

## Routes

- North wing, tip to tip: G-4, H-4, H-5, I-4. Through the small rooms, up the ramp, round the shaft and down again. Clear; F001 and F002 seen on the way.
- North wing, ring room to both balconies: H-4, H-5. The balconies read as ends with an edge. Clear.
- North wing, round the outside by corner rooms and halls: G-4, H-4, I-4, I-5, H-5, G-5. All doorways open.
- West wing, the same three: D-6, D-7, D-8, D-9; C-7, C-8, E-7, E-8. Clear.
- East wing, the same three: L-6, L-7, L-8, L-9; K-7, K-8, M-7, M-8. Clear.
- South-west wing, the same three: E-12, F-12, G-12; E-11, F-11, G-11, E-13, F-13, G-13. Clear.
- South-east wing, the same three: I-12, J-12, K-12; I-11, J-11, K-11, I-13, J-13, K-13. Clear.
- Middle building, north corridor to the machine: H-6, H-7, H-8, H-9. Open all the way, over the bridge from the south. Where the corridor leads is not known (below).

## Unsure

- **North corridor (H-6).** It fades out past y 800, as F008 settled. A newer part of E-01 (Spalose, 2026-12-29) closes a way with a wall where the ground ends and no exit or passage lies there. The brief lists no passage at this spot, but it lists no way at all into this map, so that proves little. In 3D the end is an open arch with nothing behind it. I raised nothing: an editor who knows the place should say whether it stays open.
- **Machines (F006).** The drawing of 35/2 is not in this folder, so the comparison is still to be done.
- **Colour in the shafts.** I judged by the remark and did not look down the shafts in 3D myself.

## Checks

- Doors: all 13 open. Reach: only the six buildings that stand alone, as meant. Labels, leaders and decor-check: OK; the map has no labels, as meant.
- Lint: 40 loose ends: 20 ramp sides (F002) and 20 wall ends beside openings.
- Drops with no line: 40, all at the machines in the ten wing tips, which the map draws as plain floor like the game map. 20 more lie just inside the drawn balcony ledges.
""")

import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-8']+=" decor-check flags machine.middle on wall-608: meant, the ring stands on the platform's edge."
d['summary']="The wanted change is in the finished map: each of the eleven machines is one open ring on three legs, turned to its arm, the middle one to the south, and no leg touches a wall. The ten balconies keep their ledges without arrows, every doorway is open and nothing new is wrong. Two low findings on how compose ends lines stay open."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Not changed: the slanted walls of the small rooms still run past the corridor walls as small dark points at (935, 569) and (935, 583), and at the like places in all five wings."},
{"id":"F002","status":"open","why":"Not changed: the lower ends of the ramp sides, such as ledge-23 and ledge-24 at x 966, are still cut off square in the open, at both ramps of every wing."},
{"id":"F006","status":"fixed","why":"All eleven machines are one ring on three legs at the same middles. Each opens towards its arm, and the one at (1024, 1088) to the south. No leg reaches a wall: in the wing tips 2 to 3.5 px stay free, in the middle room about 2 px. Ring and legs agree with the texture. The ring at (1024, 1088) lies on the platform's edge, which is where it stands. The drawing of 35/2 is not in this folder, so this goes by the words of the remark; a side by side look at both maps is for the zone review."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 35/3, The Garden of Ru'Hmet, regeneration ticket #1757

All 44 drawn cells looked at. The new remark is followed, and there are no new findings. F006 is fixed. F001 and F002 stay open, both low and both for compose.

## The wanted change

- **ticket-2026-12-31:** each of the eleven machines is one open ring on three legs, at the same middle as before. The ten in the wing tips open towards their arm, the one at (1024, 1088) to the south, to the bridge. No leg reaches a wall line, so no room looks divided.
- Earlier remarks still hold: the ten balconies have no arrows and whole ledges (no-drop-balconies), and the six light shafts have the colour of the land outside (light-shafts-not-brown).

## Routes

- North wing, tip to tip: G-4, H-4, H-5, I-4. From machine to machine through the small rooms, up the ramp, round the shaft and down again. Clear; F001 and F002 seen on the way.
- North wing, ring room to both balconies: H-4, H-5. The balconies read as ends with an edge. Clear.
- North wing, round the outside by corner rooms and halls: G-4, H-4, I-4, I-5, H-5, G-5. All doorways open.
- West wing, the same three: D-6, D-7, D-8, D-9; C-7, C-8, E-7, E-8. Clear.
- East wing, the same three: L-6, L-7, L-8, L-9; K-7, K-8, M-7, M-8. Clear.
- South-west wing, the same three: E-12, F-12, G-12; E-11, F-11, G-11, E-13, F-13, G-13. Clear.
- South-east wing, the same three: I-12, J-12, K-12; I-11, J-11, K-11, I-13, J-13, K-13. Clear.
- Middle building, north corridor to the machine: H-6, H-7, H-8, H-9. Open all the way, over the bridge from the south. Where the corridor leads is not known (below).

## Unsure

- **Likeness to 35/2 (F006).** The drawing of 35/2 is not in this folder. I judged by the remark's words and the texture. Size, leg length and line width still want a look with both maps side by side.
- **Middle machine (H-9).** Ring and platform edge lie on each other and read as one thick band. It can be read, and both stand where the data has them, so I raised nothing.
- **North corridor (H-6).** It fades out past y 800, as F008 settled. A part of E-01 (Spalose, 2026-12-29) closes a way where the ground ends and no exit or passage lies there. The brief lists no way at all into this map, so a missing passage proves little. An editor who knows the place should say whether it stays open.

## Checks

- Doors: all 13 open. Reach: only the six buildings that stand alone, as meant. Labels and leaders: OK; the map has none, as meant.
- Decor-check: one line, machine.middle on wall-608, meant (handoff machine-on-platform-edge).
- Lint: LINTN loose ends, the ramp sides (F002) and wall ends beside openings.
- Drops with no line: 40 at the machines in the ten wing tips, which are plain floor as on the game map. 20 more lie just inside the drawn balcony ledges.
""")

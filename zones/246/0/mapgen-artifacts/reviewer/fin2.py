import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound and reads at once. All four changed remarks are followed: both shops under the bridge are dashed, the four airships lie at their docks with the city names on their decks, and the six larger names are kept. Nothing new to raise, and F025 is fixed."
d['remarks']={
'cartographer:dutyfree-dashed':"followed: wall-31 on walls-hidden comes out dashed all round, x 991 to 1032, y 1017 to 1057, open at x 1032 from y 1033 to 1041; floor-9 is gone from interiors",
'cartographer:stables-dashed':"followed: wall-30 on walls-hidden comes out dashed all round, x 1163 to 1274, y 990 to 1050, open at x 1163 from y 1007 to 1015; floor-8 is gone from interiors",
'decorator:labels-larger-again':"followed: type, size, line breaks and turn of the six names are those of the remark; the two Air Travel Agency stand at its places, the four city names at the later ones of remark ships",
'decorator:ships':"followed: the four ship-airship stencils stand at the given middles and turns with data-live=\"ship\", and the four names at the given places on the decks; no stern line crosses a letter"}
d['new']=[]
d['changes']=[{"id":"F025","status":"fixed","why":"The dots stand at (1012, 1037) and (1206, 1018), in the middle of their rooms. Both names are where they were, and the stables' leader leaves the room 12 px from its corner."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Port Jeuno (246/0)

All 46 cells looked at. No new finding. The four changed remarks (dutyfree-dashed, stables-dashed, ships, labels-larger-again) are followed, and F025 is fixed.

## Routes

- **Residential Area to Sauromugue Champaign** (E-8, F-8, G-8 to K-8, L-8): open all the way, through the square, the eight-sided hall, the bridge and the gate. The dashed shops read as lying below the street. Nothing raised.
- **Square to Qufim Island** (F-8, F-7, E-6, F-6, F-5): one stair way and the hall, open to the dashed end. The four shut _ou5 doors are niches with a brick wall behind: looked at both side walls in 3D.
- **Square to Lower Jeuno** (F-8, F-9): fades out where the game map ends it; the arrow crosses one ring of the tower.
- **Bridge to the San d'Oria dock** (H-8, H-7, H-6, G-5) and **to the Kazham dock** (I-8, I-7, I-6, I-5): stairs, hall, terminal rooms, low way, walkway, boarding platform. All open.
- **Bridge to the Bastok dock** (H-8, H-9, H-10, H-11) and **to the Windurst dock** (I-8, I-9, I-10, J-11): the same, mirrored. All open.
- **Bridge down to Duty-Free Shop and Chocobo Stables** (H-8, I-8, J-8): both stairs lead to the dashed passage, and each shop is open to it.

## Checks that flag something, and why it is no finding

- **Reach** lists the four docks as cut off. Each way in is open; only the pale edge of the band above crosses it. The other islands are raised strips and wall tops nobody walks on.
- **Leaders**: both cross their room's outline and the two lines of the bridge's south side. Those two lines are one double edge, and the game map leads both names across it too.
- **Lint**: the loose ends are railings of the hall and bridge stairs, where people walk round the end, and the fading end of the bridge.
- **Drops** in stops.geojson along y 1062, 1114 and 1126 come from the parapet and the roofs south of the bridge, seen in 3D. No way up was seen, so no red arrow is missing.

## Unsure

- **The S of San d'Oria** and the W of Windurst come close to the thin inner line of the deck. Remark ships gives the places, so I raise nothing.
- **The rooms' class**: the cartographer notes (shops-class) that the old outlines came out dashed too in this run's preview. The remarks are followed as written; which class to keep is an editor's choice.
- **The pale outer line south of the gate** gets a shade paler at x 1444, where the way past the exit begins. Too small to raise.
- **The drops left without a line** (at most 1.5 yalm, up to 2.6 long) I judged from the list and the pictures, not each in 3D.
""")

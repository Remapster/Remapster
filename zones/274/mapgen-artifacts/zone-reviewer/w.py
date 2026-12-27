import json
def inside(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
fs=json.load(open('maps/1/walkable.geojson'))
print({k:v for k,v in fs.items() if k!='features'}, fs['features'][0]['properties'])
for p in [(928,421),(1312,357),(1504,1061),(1440,1317),(672,1061),(800,1253),(910,421)]:
    hit=[]
    for f in fs['features']:
        g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for q in ps:
            if inside(p,q[0]) and not any(inside(p,h) for h in q[1:]): hit.append(f['properties'])
    print(p,hit)
E=[]
def add(**k): E.append(k)
add(map="274/1",role="cartographer",cell="I-4",box=[1160,520,1272,632],ids=["floor-8","wall-44","wall-45","wall-46","wall-47","floor-4","wall-20","wall-21","wall-22","wall-23","floor-12","wall-67","wall-68","wall-69","wall-70","floor-16","wall-91","wall-92","wall-93","wall-94"],
 severity="medium",category="correctness",title="The four square halls are plain squares, but notched on 274/2",
 text="The square halls of 274/1 have the same shape in the data as the square halls in the corners of 274/2 (such as 274/2 D-4, x 520-624, y 520-624): in the middle of each side the wall comes in, and the walkable floor stops there. 274/2 draws these four notches, 274/1 draws a plain square, so one kind of hall looks like two (Z-01), and floor shows where nobody can walk. In this hall the walkable floor comes in to about y 537 in the north, y 615 in the south, x 1177 in the west and x 1256 in the east, 10 to 12 px or 6 to 7 yalms, far more than a nook that may go (W-07). Right is a notch in the middle of each side, in floor and wall, drawn as on 274/2: about 26 px wide at the wall and 13 px at its tip, about 9 px deep. The openings stay. Also in: F-6 (floor-4), K-7 (floor-12), H-9 (floor-16).")
add(map="274/1",role="cartographer",cell="G-3",box=[920,413,936,430],ids=["wall-116","wall-138","wall-160","wall-161","wall-184","wall-185"],
 severity="medium",category="wrong",title="Six broken floors are marked as holes, but no floor lies below on either map",
 text="The six small openings have data-hole, which tells a player that they can drop in and walk on below (W-11). The walkable floor has nothing under any of them on this map, and 274/2 lies more than 1000 yalms to the east, so it is not below either. In 3D this one shows roots and black. That makes them pits (W-12): right is data-pit=\"1\" in place of data-hole, with the same outlines, filled like the lift shaft. If you know of a floor they lead to, say which. Also in: J-3 (wall-138), L-8 (wall-160), K-10 (wall-161), E-8 (wall-184), F-10 (wall-185).")
add(map="274/2",role="decorator",cell="H-8",box=[1005,1005,1100,1040],ids=["lift.elevator"],
 severity="medium",category="readability",title="One faint Elevator label in the shaft, where 274/1 names each platform",
 text="The lift shaft is the same on both maps, with four platforms. 274/1 has an \"Elevator\" label on the paper beside each platform's way. 274/2 has a single one in the middle of the dark shaft, where it is hard to read and seems to name the shaft, not the platforms (E-10, Z-01). Right is as on 274/1: four labels of the type door on the paper, one beside each way. There is room centred at about (1109, 941), (1178, 1020), (1109, 1150) and (926, 1020), clear of the grid lines at y 960 and 1088.")
ids=["floor-17","floor-18","floor-19","floor-20","wall-115","wall-114"]
add(map="274/1",role="cartographer",cell="G-3",box=[896,385,956,450],ids=["floor-17","floor-18","floor-19","floor-20"],
 severity="low",category="correctness",title="Corridors and octagonal chambers are narrower than the same ones on 274/2",
 text="Both maps are at 1.6 px to the yalm and use the same corridor and chamber pieces, but 274/1 draws corridors 14 px wide and chambers about 48 px across, 274/2 18 px and 54 px. 274/2 follows the edge of the floor in the texture, 274/1 the walkable floor inside it. So the doorways, 12 px wide in the data, show as narrower gaps on 274/2 and hardly at all on 274/1 (R-06 of the dungeon page, Z-01). Right is the width of 274/2: corridors 18 px on the same middle line, chambers out to the texture's edge, and each doorway of doors.md 12 px wide. The walls to move are those round floor-17 to floor-20. The halls keep their outlines, apart from the width of their doorways.")
json.dump({"format":"remapster-review-delta/1","summary":"The two maps fit together: same scale, same lift shaft, no floor on both and none missing. They do not yet look like one hand: the square halls, the corridors and the lift's labels are drawn in two ways, and six pits of 274/1 are marked as holes that lead on.","new":E,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, 274 (Outer Ra'Kaznar)

Both maps are whole and match their game maps. They meet only at the lift; `passages.json` lists no passage. No floor is drawn on both maps, and I saw none missing from both.

Four findings: three medium (square halls and holes on 274/1, lift labels on 274/2) and one low (corridor widths on 274/1).

## Unsure

- **The lift as the passage.** Both maps have the same shaft with four platforms, at about 140 yalms on 274/1 and -100 on 274/2. That it joins them is my reading of this, not something the data says.
- **East gate of 274/1 (N-7).** It is drawn as an open way that fades out, with no name, and `exits.json` is empty. In 3D a large pale gate closes it. I do not know where it leads. The similar east end of 274/2 (L-8) has a plain dark door and is drawn closed. No finding, as nothing here says which zone it would be.
- **West chambers.** 274/1 (C-7) has a small platform in the middle, 274/2 (C-8) steps at the wall. The textures differ too, so I take them for two different things. They may be warps.
- **Corridor widths.** 274/1 follows the walkable floor and 274/2 the floor's edge in the texture. I chose 274/2 as the model because the doorways then show. The other way round would also make them alike.
- **Lift platforms.** They are about 36 px across on 274/1 and 32 px on 274/2. Too small to raise.
""")

import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Every hall, tunnel, ramp and passage of the data is at its place and a player can find the way through. The three faults of the ticket are still there: tree-3 in a tunnel mouth, bridges without an inner edge, and one-way arrows too large for their place. The sides of three of the six ways past the passages have also gone back to solid, and the mound in the middle hall is filled as floor."
d['coverage'].update({
"H-8":"corner steps are closed by their ledges; the mound nobody can climb is filled as floor and lightest on top; the mouths to the side tunnels are open",
"I-7":"ledge-31 crosses the way and the head of drop-east lies over it; way to 66/9 is dashed and open; bridges without inner edge",
"G-7":"ledge-30 crosses the way, a wing of drop-west lies on it; the bridges of the west hall here have no inner edge; the east stub is a closed end",
"I-10":"way south widens and turns to 66/3, open; its sides past the gate are solid, those to 66/7 dashed",
"J-9":"way from the east hall to the stub to 66/9 is open, its sides past the gate are solid, those to 66/7 dashed; ledge-37 is a short bank",
"I-6":"the north bend is whole, the way to 66/9 has solid sides past its gate; jar-cell stands clear of the wall, its door _jup is part of the jar and needs no opening"})
def c(i,s,w): return {"id":i,"status":s,"why":w}
d['changes']=[
c("F008","open","Still so: the tip of tree-3, at about (1024, 1143), stands between the wall corners (1018, 1144) and (1030, 1144), and the crown fills the ground before the mouth. Move it clear of the mouth and of all lines, or leave it out. The ticket asks for the same."),
c("F004","open","It came back: floor-3 (66/9, north), floor-6 (66/3) and floor-7 (66/9, south-east) now have data-covered=\"no\" and solid sides, while floor-2, floor-4 and floor-5 are dashed. In 3D I looked at the gates of 66/3, of 66/9 at (1088, 738) and (1280, 1122), and of 66/7 at (832, 862): all are the same wooden gate in a rock tunnel. E-02 has dashed sides at a gate, and Z-01 one look for one kind of thing. Right: data-covered=\"yes\" on floor-3, floor-6 and floor-7 too."),
]
fl=["floor-%d"%i for i in range(8,40)]
d['new']=[
{"role":"cartographer","cell":"G-7/a4","box":[820,940,1228,1226],"ids":fl,"severity":"medium","category":"missing",
"title":"The log bridges have no edge towards the hall",
"text":"At each of the 32 log bridges the ledge line stops on both sides, so the light floor lies between two open, round line ends, and the edge of the bridge itself has no line. At floor-8, for example, ledge-38 ends at (844, 957) and ledge-42 at (851, 957), with nothing between them. In the heights the bridge lies about 4 yalms over the corner step beside it (about 2.8 against -1.4), so people drop there and do not walk (W-05), and F-07 gives a bridge solid edges. Right: one solid line along the inner edge of each bridge, the side towards the hall, which joins the two ledge ends, as the ticket describes it for 66/4 at (944, 861) and the other maps of the zone (Z-01). The way along the bridge, from the raised corner to the terrace, stays open, and the faint lines under it stay. The handoff log-bridges calls the gap meant because people walk across; they walk along the bridge, not over this edge. Also in: H-7, I-7, F-8, G-8, H-8, I-8, J-8, G-9, H-9, I-9, H-10."},
{"role":"decorator","cell":"G-7/c2","box":[886,870,906,910],"ids":["drop-west","drop-east"],"severity":"low","category":"design",
"title":"The one-way arrows are too large for their narrow place",
"text":"Both arrows stand at 65 % size, and their heads, about 14 px wide, leave no floor free. The west wing of drop-west, at about (889, 889), lies on ledge-30 and its light border reaches the corner with wall-22. The east wing of drop-east, at about (1159, 895), lies over ledge-31, so the edge it crosses is hard to see. E-09 wants a smaller arrow in a narrow corridor, with about 2 px free on both sides. Right: a size of about 40 to 45 %, the tail on the high side in the south, the shaft across the ledge and the whole head on the low ground in the north, clear of wall and ledge. F001 moved drop-west at the same size; that was not enough. Also in: I-7, about (1151, 899)."},
{"role":"cartographer","cell":"H-8/c3","box":[1000,1000,1044,1045],"ids":["floor-1","ledge-27","ledge-28","ledge-29"],"severity":"low","category":"design",
"title":"The mound in the middle hall is filled as floor",
"text":"The mound rises from the ground at about 0 in steep faces to steps at about 4.5 and 8 yalms and a top at about 19. In 3D every side is a sheer bank, and no way up was found, as the handoff middle-terraces says too. The map fills it with floor, lightest on top, so it reads as a place to stand on. F-05 has bare paper inside raised ground that nobody can get onto, also where the data has ground on it, and W-08 the same for a rock people walk round. Right: the floor is left out inside the outer outline, ledge-27 with the outer side of ledge-28. The lines can stay as they are."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r0 of map 66/8, regeneration ticket

All 25 cells were looked at. No role has run since the ticket was opened, and its three faults are all still on the map.

- Tree in the tunnel mouth (H-9): F008 stays open.
- Bridges without an inner edge: new, medium, for the cartographer. It sends the map back.
- One-way arrows too large (G-7, I-7): new, low, for the decorator.

Besides the ticket: F004 is open again, as three of the six ways past the passages have solid sides once more, and the mound in the middle hall is filled as floor (new, low).

## Routes

- 66/7 north-west (G-7) to the west hall and 66/7 south-west (G-9): by G-7, G-8, G-9. Open; the ramp at G-8 reads as one.
- West hall to 66/9 north (I-6): by G-7, G-6, H-6. Open, one way down at ledge-30; raised the size of drop-west.
- West hall to the south hall: by G-9. Open.
- West hall, middle hall, east hall: by G-8, H-8, I-8. Open at all mouths; raised the mound.
- Middle hall to the north loop: by H-7, H-6. Open.
- Middle hall to the south hall: by H-9. Open in the data, looks blocked by tree-3 (F008).
- East hall to 66/9 east and the jar chamber: by I-7, I-6. Open, one way down at ledge-31; raised the size of drop-east.
- East hall to 66/9 south-east: by I-9, J-9. Open; raised its solid sides (F004).
- East hall and south hall to 66/3: by I-9, I-10. Open; raised its solid sides (F004).

## Looked at and right

- lint's gaps and loose ends are the ledge ends at the bridges (raised), the sides of the ramps and the short banks of the handoff.
- Door `_jup` belongs to the barred jar and needs no opening. The drop at (1157, 819) is the jar too.
- The drop at (1280, 1157) is a small object on the floor, as in the last review.
- The game map shows no mound, bridges, trees or side tunnels; the data has them.

## Unsure

- The other maps of the zone are not in this folder. That they close each bridge with a line is the ticket's word.
- The last review passed the bridges without edges because the zone review seemed to ask for it. The ticket, W-05 and F-07 say otherwise.
- F004: no note here says why three floors were set back to solid. If an editor did it, that stands, and the other three should follow.
- The terraces and corner steps of the middle hall cannot be reached either, by the data. I left them as floor, as they carry the bridges and match the walked ones of the other halls. By the letter of F-05 they could be bare paper as well; an editor may want to say.
- The 40 to 45 % for the arrows is an estimate from the drawing.
""")

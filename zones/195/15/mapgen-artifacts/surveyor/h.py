import json
H=[
("one-trim",None,"One trim, halls, shows the whole map: no hall lies over another. Ceilings and the lintels of the stone door frames (isiwaku1) are cut; the jambs stay, so the frames show the true width of each doorway.",[172,188,336,314]),
("ledge-over-hall",None,"The strip along the west wall of the east hall is a stone ledge at 52 yalm, 4 yalm over the hall floor (48), with a doorway behind it to map 195/17. It is floor and shows; it is not a bridge, though the brief lists it as a piece that crosses the floor (P13). Under it are only shallow niches of the hall floor, hidden by the ledge in this trim. I saw no stairs from the ledge to the hall, so the way looks like a one-way drop from 195/17 into the hall.",[320,275,325,285]),
("broken-walls",None,"Four doorways between the ring of corridors and the small chambers hold a broken wall (to2): waist-high stones below, a hole above. The floor data runs on under them, so the walkable floor joins there, but the game map draws all four ways closed. I could not tell from the data whether people get over. They stand at about (232,229), (232,267), (213,248) and (251,248).",[211,227,253,269]),
("bone-pits",None,"The pale squares in the four large halls (nine each) and in the centre chamber are shallow, stone-rimmed beds of bones, not openings to a lower floor. The preview traces only four of the nine in each hall; the game map draws none.",[172,188,291,308]),
("hall-edges",None,"The four large halls are sunken: floor at about 28 yalm, a step at 30 along the sides, niches between pillars at 32, level with the corridors. The inner line of the preview is that edge, the outer strokes are the back walls of the niches.",[172,188,291,308]),
("missing-lines",["cartographer"],"The preview has gaps in the side walls of the climbing corridors in the east (x 328 from 256 to 304; x 304 to 314 at 230 and 264) and around the four small side niches near the centre. The walls are there and close these ways; tracing settings did not bring the lines. Take the edge of the floor.",[227,227,331,305]),
("small-things",["cartographer"],"Small pale oblongs in the corridors and the two eastern halls are slabs and coffins lying on the floor; the small square block in each of the four small chambers is a stone stand. Floor goes on under them.",[172,188,336,314]),
("specks",["cartographer","reviewer"],"Tiny specks away from the map, near (298,304), (293,319) and (280,145), have no floor under or beside them: crumbs of geometry, not places.",[260,130,300,322]),
("exit-bend",None,"The Batallia Downs exit line lies at about (328,305). The corridor's geometry goes on past it, bends east and is cut at (336,312). The game map runs it straight south and does not draw the bend.",[325,303,336,314]),
("bare-floor",["cartographer"],"Grey in the cover picture at about (314,230): a patch of floor data at 38 yalm north of the corridor corner, with nothing drawn over it. It lies behind the wall and is no part of the corridor.",[311,227,316,231]),
]
out=[]
for i,f,t,b in H:
    d={"id":i,"text":t,"applies_to":{"box":b}}
    if f: d["for"]=f
    out.append(d)
json.dump(out,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report: The Eldieme Necropolis, 195/15, r0

## The trim

One trim, `halls`. The floor climbs from 27 to 64 yalm, but no hall lies over another.

- `cut` 3 yalm over the floor: ceilings of halls and corridors.
- `notfloor` on the stone door frames (`isiwaku1`): their tops, 5 to 6 yalm up, counted as floor and kept the lintels in the picture. Now the cut takes the lintels and leaves the jambs.

Cover: 98.3 % of the target and of the whole floor, passed (97.4 % before the `notfloor`). No patch of 20 square map units or more is missing. What stays hidden is thin seams at corridor ribs, the door frames, and the niches under the ledge in the east hall.

I looked at the picture, the cover, the heights and the wall preview. The preview has 237 lines; I left the tracing at its defaults.

## Remarks and findings

None this round. The game map draws no shape that the trim removes.

## Unsure

- `broken-walls`: four doorways hold a broken wall. The floor data runs through; the game map draws them closed. I do not know if people can pass.
- `ledge-over-hall`: the way from 195/17 looks like a one-way drop of 4 yalm. I judged this from the 3D view, not from a test of the way back.
- `missing-lines`: gaps in the preview along the climbing corridors. `city_deepest_line_yalm` 14 and `reach_yalm` 3 changed nothing there, `city_shortest_line_yalm` 2.5 only added short strokes, so none is saved.
""")

import json
B=lambda *b:{"box":list(b)}
D,R=["decorator"],["reviewer"];DR=D+R
h=[
("walls-from-floor",R,"The walls follow the edge of the walkable floor, simplified, not the traced lines, which cut corners by 3 to 5 px in places. The traced ids are kept. The gap in the tracing on the north wall of the great cave near (958, 1055) is closed.",B(712,828,1344,1280)),
("ways-not-on-game-map",DR,"Two ways are open here that the game map does not draw: the ramp from the north cave down to the great cave, and the ramp from the great cave up to the south-east cave. The walkable floor runs through both.",B(1044,990,1190,1128)),
("west-pond",D,"The pond has its outline (rock wall in the north, a bank 2 to 3 yalm high in the south) and no floor in it. It needs the water fill; until then it looks like bare paper.",B(714,1033,748,1060)),
("pit-platform",DR,"The pale square is the stone platform, laid floor with straight edges and no wall lines: its sides are steps people walk up. Only the four corner blocks are about 1.5 yalm high. Steps lie on all four sides. The basin in the middle, about (1048, 1112) to (1064, 1128), is left as floor because it goes down in low steps; the surveyor calls it no floor, and the brief is unsure about water in it. It needs a landmark to make sense.",B(1040,1104,1072,1136)),
("great-cave-clutter",DR,"Pillars, stumps, fallen trunks and shallow hollows have no lines: all are small, and the game map draws none. The report of drops names them. The mound at (980, 1110) to (1010, 1142) has an edge of about 1.1 yalm in places and is a slope elsewhere; it has no ledge either.",B(925,1044,1128,1196)),
("east-terrace",DR,"The low terrace in the north of the east cave has no ledge: its front is at the climb limit, 1.1 yalm at the west and east ends, and a slope between. A short ledge at the west end was tried and looked like a stray hook.",B(1298,1040,1336,1068)),
("ways-past-exits",DR,"The ways past both exits stop about where the game map stops, 31 to 34 px past the zone line. The data goes on round a bend at each. So the marker zone_2 at (1333, 916) lies past the drawn floor. Both ways are set as not covered, so that they look alike.",B(800,840,1344,964)),
("height-tone",R,"The caves in the north and east lie about 27 yalm above the great cave, but the preview shows them in the same tone. Other heights for the tone, and a trial with the north-west way as its own floor piece, changed nothing to be seen; the heights are left as measured.",B(712,828,1344,1280)),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Aydeewa Subterrane, map 68/1, r0

There were no findings and no feedback in this round.

## Drawn

- All caves and tunnels as one natural floor with natural walls, from the walkable floor's edge, simplified. The traced ids are kept.
- The west pond's outline and its bank; the stone platform as laid floor; the ways past the two exits to Bhaflau Thickets.

## Moved or left out on purpose

"""+''.join(f"- **{i}**: {t}\n" for i,f,t,a in h if i not in('height-tone',))+"""- The traced spurs at the three open mouths, and the stray line at (814, 1061), are not used.

## Checks

`svgq.py lint`, `reach` and `doors` are clean. The list of drops still names places inside the floor with no line: those looked at are pillars, stumps, trunks, the platform's corner blocks and low steps. Not every row was checked one by one.

## Unsure

- Whether the way past the east exit should go on to the marker zone_2 at (1333, 916). The game map stops before it.
- Whether the basin in the platform is water, a pit or plain floor.
- Whether the terrace in the east cave should have a ledge.
- **height-tone**: """+h[-1][2]+"\n")

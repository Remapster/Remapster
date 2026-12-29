s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("(898,935),(911,945),(921,959),(925,975)","(895,935),(901,943),(904,952),(913,957),(922,963),(925,975)")
r("(880,947),(893,951),(904,962),(908,975)","(880,947),(888,951),(895,961),(905,972)")
r("(985,1244),(966,1244)]","(985,1244),(972,1244)]");r("(984,1229),(966,1230)]","(984,1229),(972,1230)]");r("(956,1236)","(963,1237)")
r("way=unary_union([q for q in polys(way) if q.area>25])","way=unary_union([q for q in polys(rnd(way.buffer(-.9).buffer(1.2).intersection(way))) if q.area>25])")
r("[q.buffer(.3) for q in(x72,x74,x70)]","[q.buffer(-1.5).buffer(1.8) for q in(x72,x74,x70)]")
r(".union(cuts.buffer(4,cap_style=2).intersection(full.buffer(.8)))",".union(cuts.buffer(4,cap_style=2).intersection(full.buffer(.8))).union(unary_union([LineString(c).buffer(4,cap_style=2) for c in [[(778,783),(771,796)],[(899,1126),(911,1128)],[(1085,1249),(1081,1261)],[(1117,1022),(1112,1011)]]]))")
open('scratch/build.py','w').write(s)
hand=[
("chasm-pit",0,None,"The chasm is a pit (W-12). Its bottom at -40 yalm in the data is an invisible surface. The data has it in three pieces with straight ends; I joined them round (900,955) and (1050,1062) into one line as the game map draws it, so nothing in the data stands behind those two joins.",[796,736,1062,1250]),
("chasm-ways-wide",0,None,"The ledge ways along the chasm and its five bridges are only 3 to 4 px wide in the data. They are drawn about 8 px wide, so that floor shows between their two lines; the pit is narrower there.",[836,808,1028,1208]),
("chasm-ledge-ends",0,["decorator","reviewer"],"Short lines across the ledge ways at (861,871), (1002,1160) and (1020,1159): drops of about 20 yalm between a higher way in the north and a lower one in the south. I did not see whether players use them as a way down.",[854,866,1026,1164]),
("covered-ways",0,None,"All tunnels between the plains, the chasm and the exits are covered ways (E-08), as the game map shows only mountains there. Mountains must leave the dashed lines clear.",[768,764,1122,1312]),
("exit-z074-drop",1,["decorator","reviewer"],"The tunnel from exit z074 ends at (1072,982) at a shelf 5 to 7 yalm over the next tunnel: a drop from north to south with no way back, so reach calls the exit cut off. It needs a red arrow pointing down (E-09).",[996,850,1084,990]),
("tunnel-wall-919",0,["reviewer"],"The dashed line at (919,1167) parts two tunnels that lie side by side, about 0 and -19 yalm high. They join only by the loop in the south.",[908,1158,930,1178]),
("doors-in-the-open",0,None,"The 22 doors of the brief stand in the open plains with no wall or room at them, so nothing is drawn. I take them for the game's movable obstacles.",[590,925,1460,1265]),
("tor-cracks",0,None,"The dark star on top of Parradamo Tor is five deep cracks in the hilltop, drawn as pits. The broken lines round the hill are its cliffs; the gaps between them are the slopes people can climb.",[1244,1020,1380,1180]),
("mounds",0,None,"The thin arches in the plains are mounds of about 5 yalm. They stand where the heights have them, not where the game map prints its arcs. Steep strips on their flanks too short to matter have no line.",[560,780,1520,1325])]
import json
json.dump([{k:v for k,v in dict(id=i,**({'for':f} if f else {}),text=t,**({'meant':True} if m else {}),applies_to={'box':b}).items()} for i,m,f,t,b in hand],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Attohwa Chasm, 7/0, round r0

First drawing. There was no feedback and there were no findings.

## Drawn
- The two plains with natural walls, their four large standing rocks, and thin arches north of the mounds.
- Parradamo Tor with its cliffs, open where the slope can be climbed, and the cracks on its top as pits.
- The chasm as one pit, with the ledge ways along it and its five bridges.
- All tunnels as covered ways, and the ways past the three exits.

## Moved or left out on purpose
- The three pieces of the chasm are joined into one line, as on the game map.
- Ledge ways and bridges are about twice as wide as in the data, else their two lines would touch.
- Traced lines on the mounds are left out where the drop is short and people walk round it. The arches stand for them.
- Small rocks under about 40 square yalm, and the ridges outside the floor, are left out.
- The 22 doors stand in the open, with no wall at them.

## Unsure
- Whether players drop down at the three breaks in the ledge ways, (861,871), (1002,1160) and (1020,1159).
- That the tunnel from exit z074 works one way only: seen from the heights, not tried.
- Whether so many of the mounds' steep flanks may go without a line (W-05).
- The game map may lie off the data, so the plains were compared with it by shape only.
""")

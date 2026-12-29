import json
N=[]
def f(m,role,cell,box,ids,sev,cat,title,text): N.append(dict(map=f'129/{m}',role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
C='cartographer';D='decorator'
f(18,C,'H-7',[1030,900,1145,1072],['wall-tb9004','wall-te0912','wall-td99ab','wall-tdd88e','wall-td470e','wall-t70f12','wall-t57c76','wall-t00b00','wall-tfcbef'],'medium','wrong',
 'The four chasms round the arena are not drawn as pits, as they are on the other maps',
 'At (1055,925), (1105,943), (1112,993) and (1106,1040) the cave wall is split by a chasm whose bottom lies at about -32.5 yalms, 12 below the floor (-20); the texture is black there. Here each is a gap between two loose lines with bare paper inside, so it reads as a way out that fades away. Maps 1, 3, 4, 5, 8, 9, 10, 13, 14, 15, 16 and 17 draw the same chasms as closed outlines with data-pit="1", filled brown (W-12, Z-01). Right: one closed rm-s-wall with data-pit="1" for each chasm, its inner edge where the floor ends, in the manner of map 9 or 17, in place of the loose line pairs; the arena wall joins each outline on both sides. Also in: I-7, I-8, H-8.')
f(16,C,'I-8',[1106,1003,1124,1021],['ledge-5'],'low','wrong',
 'The small hole in the dead-end tunnel is not filled',
 'ledge-5 goes round a dark hole about 5 yalms deep, but is a plain outline with floor colour inside, so it reads as a rock. The same hole in the same kind of tunnel is a filled pit on map 3 (wall-taf101), map 5 (wall-2) and map 13 (wall-1). Right: the closed line with data-pit="1" and its shape taken out of the floor (W-12).')
f(4,C,'I-9',[1090,980,1212,1265],['wall-4','wall-5','wall-6','wall-7','wall-8','wall-9','wall-10','wall-11','wall-12','wall-13','wall-14','wall-15'],'low','design',
 'The pits are cut short and end in pairs of loose lines',
 'The four chasms (wall-4 to wall-7) are filled only near the floor; behind the fill two loose lines run on over bare paper (wall-8 to wall-15). Every other map with filled chasms closes the outline and draws no such lines, so here one chasm is drawn in two ways at once (Z-01). Right: no loose lines; let each closed outline run on into the chasm where it should look longer, as on maps 9 and 17. Also in: I-8.')
f(15,C,'H-8',[1066,962,1114,1010],[],'low','missing',
 'The spiral rise has no ledge, though its twins on maps 3 and 13 have one',
 'The spiral at (1088,987) is raised ground: it stands 2 to 4 yalms above the floor round it, with a steep outer side. Maps 3 (ledge-1) and 13 (ledge-t031c2) draw the same rise as a ledge, rm-s-wall. Here only a thin decoration line shows it. Right: a ledge along the top of the outer side, winding in as on map 3 (W-05, Z-01), open where the rise can be walked up. The decorator has a finding to take the decoration out. Also in: I-8.')
f(15,D,'H-8',[1066,962,1114,1010],['fossil'],'low','design',
 'The spiral is a thin decoration here and a ledge on maps 3 and 13',
 'One thing is drawn in two ways (Z-01): fossil is a rm-s-decoration line, while maps 3 and 13 show the same raised spiral with a wall line, which fits its height of 2 to 4 yalms. Right: take fossil out, together with the ledge that the cartographer is asked to draw there. Also in: I-8.')
f(13,C,'H-8',[955,967,999,1011],['ledge-t031c2'],'low','correctness',
 'The spiral is an open ring here, not a spiral as on map 3',
 'ledge-t031c2 goes once round and stops, so it reads as an unfinished circle. Texture and heights show the same spiral as on map 3, turned: the edge winds on inwards to the raised middle at (977,989). Right: let the line wind in from its inner end for about half a turn more, as ledge-1 of map 3 does.')
f(15,D,'I-7',[1145,917,1175,948],['shell','shell-ribs'],'low','design',
 'One shell is drawn here, and none of those on maps 1, 3, 8 and 17',
 'The texture has the same fan shells on map 1 (1224,953), on map 3 (five in the great hall), on map 8 ((1051,1146) and (1091,1138)) and on map 17 (three in the south hall), and none is drawn there, nor does the game map draw any. A player takes the single one for a special place. Right: take shell and shell-ribs out, so that the maps agree (Z-01).')
f(5,D,'H-9',[1005,1090,1035,1160],['oneway.raised-middle'],'low','design',
 'The raised middle has a red arrow; the same terraces on maps 7, 10 and 15 have none',
 'The terrace has a ramp at its north end (1011,1040) and one at its west end (970,1097), and the floor goes round it, so people walk up and down. Maps 7, 10 and 15 (three terraces) are built alike, with ledges of the same height and ramps, and have no arrow. All other arrows of the zone stand where a drop across a tunnel lets people through one way only. Right: take this arrow out, so that a red arrow means the same on every map (Z-01, E-09).')
for m,cell,box,ids,where in ((2,'G-9',[914,1110,934,1130],['wall-1'],'(924,1123)'),(4,'I-8',[984,918,1166,1040],['wall-t4c9ab','wall-16','wall-17'],'(1157,1032), (1150,1014) and (990,926)'),(15,'H-10',[1005,1025,1152,1280],['wall-2','wall-3'],'(1143,1031) and (1015,1271)')):
    f(m,C,cell,box,ids,'low','design','Small rocks are outlined here and left out on the other maps',
     f'The outlines at {where} go round small standing rocks. The same rocks stand on nearly every map, for example at (986,863) on map 5, (1000,1057) on map 7, (906,1046) on map 10 and (1018,1022) on map 18, and only maps 2, 4 and 15 outline a few of them. Level of detail is to be the same on all maps (Z-01), and small free-standing things are left out (W-08 and the rule on small holes in the floor). Right: take these outlines out and leave plain floor.'.replace('W-08 and the rule on small holes in the floor','style guide, Walls'))
s="All 46 passages in passages.json lie at the same place on both maps and are open on both; titles agree, there are no labels or exits, and no floor is missing or drawn twice. The maps differ in how they draw the same things: map 18 leaves its four chasms unfilled where twelve other maps fill them, and small holes, spirals, a shell, small rocks and one red arrow are not treated alike."
json.dump({"format":"remapster-review-delta/1","summary":s,"new":N,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0 of zone 129

"""+s+f"""

{len(N)} findings: one medium (map 18, the chasms), the rest low.

## What I am unsure of

- **Chasms.** The game map draws them as pairs of open lines, as map 18 does. Twelve maps fill them brown as pits (W-12), so I took map 18 as the one to change. If the editors prefer the lines of the game map, the other twelve would have to change instead.
- **How much of a chasm to draw.** Its shape behind the cave wall is cut short by different amounts, also among the filled ones (maps 1, 13 and 14 short, maps 9 and 17 nearly whole). I raised only map 4, where loose lines are added.
- **Spirals.** They are 2 to 4 yalms high, measured in the height map. I did not test where they can be walked up.
- **Shells and small rocks.** Taking out the few that are drawn is the smaller change. Drawing them on all maps would be as consistent.
- **The arrow on map 5.** Read strictly, E-09 could ask for an arrow at every ledge of a terrace. I followed what the other three maps do.
- **Floor tone at passages.** It can differ a little between two maps (11 and 12, 17 and 18), since each map has its own main floor. The style guide has it so; no finding.
""")

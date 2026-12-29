import json
def f(m,role,cell,box,ids,sev,cat,title,text): return dict(map=f'75/{m}',role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
form="a 20 by 20 px square (rm-f-paper rm-s-building) with a circle of radius 6 in its middle, as teleporter.base and teleporter.disc on 75/1"
new=[
f(3,'cartographer','H-8/c1',[995,931,1053,989],[],'medium','missing','The cross of walls in the middle chamber is missing',
 "The chamber round (1024, 960) has a column in its middle and four high panel walls from it to four more columns, a cross about 26 px wide. A player has to walk round it. ./mg view 75 3 --at 1010,979 --yaw 35 --pitch -15 shows it. 75/1 has the same cross in three chambers and draws it, as in its North Chamber (wall-84 and wall-85); here the chamber is empty. Right: two built walls that cross, from (1011, 960) to (1037, 960) and from (1024, 947) to (1024, 973). No other chamber of this map has one."),
f(3,'decorator','G-7/c3',[886,886,906,906],[],'medium','missing','The six teleporter platforms are missing',
 "Six chambers have the raised square platform with the round blue disc in the texture, at (896, 896), (1152, 896), (832, 1152), (1216, 1152), (960, 1280) and (1088, 1280). 75/1, 75/2 and 75/4 draw theirs; here the chambers look like any other, though these platforms are what a player looks for at the end of each way. Right: at each of the six positions "+form+" (Z-01). Also in: I-7, G-9, J-9, H-10, I-10."),
f(5,'decorator','H-9/c4',[1014,1174,1034,1194],[],'medium','missing','The five teleporter platforms are missing',
 "The texture has the raised square platform with the round blue disc five times: in the south chamber at (1024, 1184), in the west chamber at (960, 1120), in the east chamber at (1088, 1120), and in the north hall at (981, 1013) and (1067, 1013). 75/1, 75/2 and 75/4 draw theirs; here there is none. Right: at each of the five positions "+form+" (Z-01). Also in: H-8, I-9."),
f(2,'decorator','H-10/c3',[1014,1270,1034,1290],['teleporter-northwest','teleporter-northeast','teleporter-centre','teleporter-southwest','teleporter-southeast'],'medium','design','The teleporters are drawn otherwise than on 75/1 and 75/4',
 "Each teleporter here is one bare circle of radius 8. 75/1 and 75/4 draw the same thing as a square platform with a disc in it, and the texture shows that square here too. One landmark has one drawing on all maps (Z-01). Right: at each of the five positions "+form+", round the middle the circle has now. Also in: G-8, I-8, H-11, I-11."),
f(4,'decorator','H-8/c3',[1014,1046,1034,1066],['teleporter-west-disc','teleporter-east-disc','teleporter-middle-disc'],'low','design','The teleporter discs are a little smaller than on 75/1',
 "The three discs have radius 5 and no fill of their own; that of 75/1 has radius 6 and the paper fill. In the texture the disc has about radius 6. Right: radius 6 and rm-f-paper rm-s-building, so that all maps have one drawing (Z-01). The squares are right as they are. Also in: G-9, J-9."),
f(4,'cartographer','H-8/c1',[803,835,1245,1277],['wall-1','wall-4','wall-7','wall-8'],'medium','design','Doorways are drawn as short necks, on the other maps as one wall with a gap',
 "Between a chamber and the next corridor or chamber this map draws two walls about 5 px apart with a small neck between them, such as at (1024, 960), (1024, 1024) and (864, 1184). 75/1, 75/2, 75/3 and 75/5 draw the same doorways as one wall with a gap in it, and so does this map at (864, 864) and (1184, 864) (wall-2, wall-3, wall-5, wall-6). At normal size the double lines read as thick blots, and the map looks as if another hand drew it (Z-01, W-07). Right: the corridor's long walls run on to the chamber's wall, and that one wall has the 8 px gap where it is now; between two chambers side by side one shared wall, as in the West Row of 75/1; between two corridor pieces one cross wall, as at (864, 864). Adapt floor-1, floor-2 and floor-3 to it. Shape and place of the chambers, halls and corridors stay. It is so at every other doorway of the map."),
f(2,'decorator','G-7/c3',[866,866,926,926],[],'low','missing','The plinths in the four great halls are missing',
 "The great hall of 75/1 shows its four rounded plinths and the column in the middle (plinth.nw, plinth.ne, plinth.sw, plinth.se, hall-column). The four halls here, round (896, 896), (1152, 896), (896, 1280) and (1152, 1280), have the very same plinths and column in the texture and are empty. Right: the five shapes of 75/1 in each hall, at the same distance from its middle, which is (1024, 1088) on 75/1 (Z-01, T-07). Also in: I-7, G-10, I-10."),
f(3,'decorator','H-6/c3',[994,738,1054,798],[],'low','missing','The plinths in the four great halls are missing',
 "The great hall of 75/1 shows its four rounded plinths and the column in the middle (plinth.nw, plinth.ne, plinth.sw, plinth.se, hall-column). The four halls here, round (1024, 768), (832, 1024), (1216, 1024) and (1024, 1152), have the very same plinths and column (./mg view 75 3 --at 1024,798 --yaw 0 --pitch -20 --height 4) and are empty. Right: the five shapes of 75/1 in each hall, at the same distance from its middle, which is (1024, 1088) on 75/1 (Z-01, T-07). Also in: G-8, J-8, H-9."),
f(2,'cartographer','G-6/c3',[833,773,959,836],['wall-1','wall-56','ledge-t88b69','ledge-t27a45'],'low','design','The round ends of the two north halls have corners, that of 75/5 is a smooth arc',
 "The outer wall and the ledge inside it are made of short straight pieces whose corners show. 75/5 has the same outer wall and draws it as one arc of radius 85 (wall-3), and its ledge is round too. Right: in wall-1 one arc of radius 85 from (833, 801) to (959, 801), with its top at y 773; in ledge-t88b69 a round end from (877, 826) to (915, 826) with its top at y 806; the same in wall-56 and ledge-t27a45, and in the edge of floor-1 (Z-01). Also in: I-6."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The five maps have the same frame, title, colours, stairs and line widths, and each matches its game map. No floor is missing from all maps or drawn on two, and no way on foot joins them: the teleporters do. What does not fit is how the same things are drawn: teleporters in three ways or not at all, a cross of walls that 75/3 leaves out, doorways of another kind on 75/4, and plinths on 75/1 only.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0 of 75 (Bhaflau Remnants)

All five maps were looked at whole beside the game map, and closer beside the texture. Nine findings: five medium (75/2, 75/3 twice, 75/4, 75/5) and four low (75/2 twice, 75/3, 75/4). 75/1 has none.

## Passages, names, floor

- `passages.json` lists no passage and `zone.webp` shows no floor that meets. The maps are apart in the game, so nothing could be followed from both sides.
- No map has a label or an exit, and the game maps print none but the title.
- No floor is drawn on two maps, and none was seen that is missing from all.

## Unsure

- **Teleporters.** The style guide lists signs for warps under "Not built yet". The findings ask for the platform as a landmark, because three maps have it already (Z-01), not for a sign. If the editors want none for now, the other way to one style is to take them out of 75/1, 75/2 and 75/4. That each blue disc is a teleporter is taken from the names on the maps and from its look; the data here does not say so.
- **Plinths.** They are about 1 yalm high and the game map does not draw them. Leaving them out on 75/1 would make the maps alike as well. The findings go the other way because the plinths carry columns and tell a hall apart.
- **Doorways of 75/4.** Its necks are nearer to the true shape than the single walls of the other four maps. The finding follows the four maps and the simpler outline (W-07).

## Seen, not raised

- 75/1 has gaps of 10 px at its doorways, the other maps 8 px, which is the true 5 yalms. It is 1 px on each side and hardly shows.
- The stairs have four lines on 75/2 and 75/5 and five on 75/1, 75/3 and 75/4.
- The bowl in the north hall of 75/5 is marked as a hole (`wall-4`). Whether people can walk on below it, or it is a pit (W-12), is a question for that map's own reviewer. No other map has one.
""")

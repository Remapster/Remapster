import json,re
def ids(m,pat): 
    s=open(f"maps/{m}/drawing.svg").read()
    return [i for i in re.findall(r'<(?:path|circle)[^>]*?\bid="([^"]+)"',s) if re.match(pat,i)]
why=("My earlier finding F001 asked for the opposite on 177/9 and was wrong: I had seen only the bare corridors of three maps then. All nine maps have the same worn stone, but it is a building. mg view shows bands of six-sided tiles and moulded pillars round the oval halls (177/7 at 896,896, yaw 90), tile bands and ornament on the walls (177/1 at 1024,416, yaw 90) and carved doors (177/3 at 1152,896, yaw 270). The corridors repeat one ribbed piece, and the game map draws them straight. So the ground is laid stone (W-01, W-02, F-01), and 177/1, 177/2, 177/3, 177/4, 177/7 and 177/8 are drawn so. Z-01 wants one hand. ")
right=("Right: all floor as rm-f-floor_built, the short way past the passage too, and all walls as rm-s-wall_built: long straight corridors with cut corners, the halls as smooth rounds without the half columns, the small rooms as straight-edged crosses, as on 177/2. The tiled middles then have the same colour as the floor round them and need no shape of their own. ")
def big(m,cell,box,door,extra=""):
    return {"role":"cartographer","map":f"177/{m}","cell":cell,"box":box,"ids":ids(m,"floor|wall"),"severity":"medium","category":"wrong",
     "title":f"177/{m} is drawn as natural ground, the other six maps of the palace as built",
     "text":f"Floor and walls here are natural (rm-f-floor_field, rm-s-wall). "+why+right+door+" Keep every opening and the passage open. If the walls of the stairs move, the stair lines have to meet them again."+extra}
def small(m,cell,box,i,shape,where):
    return {"role":"cartographer","map":f"177/{m}","cell":cell,"box":box,"ids":i,"severity":"low","category":"design",
     "title":f"The small rooms of 177/{m} are {shape}, on 177/2, 177/5, 177/6 and 177/9 they are crosses",
     "text":f"The small rooms at {where} are drawn as {shape}. In the data all small rooms of the zone have one shape, a cross with four short, blunt arms, and 177/2, 177/5, 177/6 and 177/9 draw that. The corners between the arms are about 8 px (2.5 yalms) deep and wide, so W-07 does not drop them. Z-01 wants one style for one kind of thing. Right: the straight-edged cross as at (1190, 992) on 177/2, after the traced walls, with the openings to the corridor as they are."}
def stub(m,cell,box,i):
    return {"role":"cartographer","map":f"177/{m}","cell":cell,"box":box,"ids":i,"severity":"low","category":"design",
     "title":"The way to 177/1 ends square and does not fade out",
     "text":"Both walls of the stairs stop square at y 832, and a pale patch of floor without sides lies past them. On 177/2 to 177/6 and 177/9 the walls run on and fade out with the floor (E-02, E-03). The oval hall below leaves no room for 32 px. Right: as on 177/3, where the hall is as close: let floor-2 begin inside the stairs, about 20 px before the edge, so that its floor and both walls fade out together before the hall. Do not touch the hall's wall."}
new=[
 big(5,"H-8",[875,747,1337,1211],"The two hall doors at (1152, 960) and (1216, 1152) are 18 px wide, with a short wall on each side, as at (832, 1152) on 177/2."),
 big(6,"H-8",[837,751,1211,1305],"The hall door at (896, 1088) is 18 px wide, with a short wall on each side, as at (832, 1152) on 177/2."),
 big(9,"H-8",[837,711,1211,1299],"The hall door at (1152, 832) is 18 px wide, with a short wall on each side, as at (832, 1152) on 177/2."),
 small(3,"H-7",[972,839,1076,1209],["wall-7","wall-9","floor-1"],"eight-sided","(992, 854), (1056, 854), (992, 1190) and (1056, 1190)"),
 small(4,"H-9",[843,1165,1077,1211],["wall-14","wall-15","wall-16","wall-17","floor-1"],"rounds","(864, 1190), (928, 1190), (992, 1190) and (1056, 1190)"),
 small(7,"H-7",[838,908,1210,1210],["wall-%d"%i for i in range(26,34)]+["floor-1"],"eight-sided","(992, 936), (1056, 936), (992, 1190), (1056, 1190), (856, 992), (856, 1056), (1190, 992) and (1190, 1056)"),
 small(8,"H-7",[838,908,1210,1210],["wall-4","wall-5","wall-7","wall-9","wall-10","floor-1"],"eight-sided","(992, 936), (1056, 936), (992, 1190), (1056, 1190), (856, 992), (856, 1056), (1190, 992) and (1190, 1056)"),
 stub(7,"I-6",[1131,810,1173,846],["floor-2","wall-1","wall-2"]),
 stub(8,"G-6",[875,810,917,848],["floor-2","wall-1","wall-2"]),
 {"role":"cartographer","map":"177/8","cell":"G-7","box":[948,870,1100,1178],"ids":["wall-1","wall-2","wall-3","wall-4","wall-6","wall-7","wall-8","wall-10","wall-11","floor-1"],"severity":"low","category":"correctness",
  "title":"Four doorways of the oval halls are as wide as the corridor",
  "text":"At (960, 896), (1088, 896), (960, 1152) and (1088, 1152) the corridor runs into the oval hall at its full width, 29 px. The texturemap shows a doorway between posts there, about 12 px wide, and 177/7, which has the same four halls, draws it so. R-06: a doorway has its true width, also where the game map draws it as wide as the corridor. Right: a narrow neck at each of the four, as at (960, 896) on 177/7. The doorways to the north-south corridors on this map are already narrowed. Also in: I-7, H-9."},
]
for f in new: f["ids"]=[i for i in f["ids"] if i in ids(f["map"][4:],".")]
d={"format":"remapster-review-delta/1",
"summary":"All eight passages meet: both sides are open and lie where the other map says, and no floor belongs to two maps. Titles and the names of the exits agree. The maps are not drawn by one hand: 177/5, 177/6 and 177/9 show natural ground, the other six a built palace. With all nine maps to see, built is right, so my earlier finding F001 was wrong. The rest is small: the shape of the small rooms, two passages that do not fade out and four doorways that are too wide.",
"new":new,"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0 with all nine maps, 177 (Ve'Lugannon Palace)

Ten findings, all for the cartographer: three medium and seven low.

## A mistake of mine

In the earlier run I had 177/9 changed from built to natural (F001), because the corridors of the three maps I had then showed bare stone. The six new maps show tile bands, moulded pillars, carved doors and ornament: the palace is a building. I now ask for 177/5, 177/6 and 177/9 to be drawn as built, which undoes F001 on 177/9. The laid discs of F002 then no longer stand out from the floor. The crosses of F003 stay.

## Unsure

- **Built or natural.** The stone in the corridors looks the same on all maps and has no tiles, so the style guide can be read both ways. I went by the whole building and the game map. A word from the editors would settle it before three maps are drawn again.
- **Small rooms.** The game map draws circles, the data has crosses. I ask for crosses on all maps.
- **Doorways of the oval halls.** Their width differs a little: 12 px on 177/2 and 177/7, about 18 on 177/3 and in part on 177/4, 20 on part of 177/8. On 177/1, at half the scale, the corridors join these halls without a neck. I raised only the four on 177/8 that are fully open.
- **177/1, north-west and north-east stairs to Ru'Aun Gardens.** They end square, short of the floor in the data, because the passages to 177/2 and 177/5 lie right behind them. I left this to the map's own reviewer.
- **Pillars.** Only the great hall of 177/3 has them drawn. In the data I found none in the great hall of 177/4, so I take the difference as right. I did not check every hall of 177/1 for them.
""")
for f in new: print(f["map"],f["severity"],f["cell"],len(f["ids"]),f["title"])

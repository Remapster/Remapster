import json,pathlib
o=pathlib.Path(__file__).resolve().parent.parent/'out'
D=['decorator'];DR=['decorator','reviewer'];R=['reviewer']
H=[
('kulatz-reached',['surveyor','reviewer'],'The brief says players do not reach Kulatz Bridge and West Gate. I drew them with full lines all the same: homepoint_1 (758, 1161) stands on this floor, the 3D view shows open stairs from Firewater Circle and from the arc stair and no barrier, and the data puts a water sheet at 9.95 over just this box, which probably took the walkable floor away. If it is closed after all, its walls need data-unreached.',[504,1144,860,1464],0),
('kulatz-shops-shape',DR,'The three long round-ended shapes on the south-east side of Kulatz Bridge are the whole shops, closed walls with floor inside. The game map fills only the round outer ends with gold. Between them stairs lead up to a landing: (735, 1275) to (757, 1300) and (681, 1329) to (703, 1354).',[616,1216,816,1416],1),
('west-gate-shut',DR,'West Gate has shut doors, so its wall is closed, as on the game map. Two gold towers belong at about (518, 1384) and (572, 1432). The outline south-west of it, round the bare court, comes from the game map only; the data has little there.',[480,1340,624,1552],0),
('galkan-gate-shut',DR,'The south gate of Galkan Bridge has shut doors in the bank wall. The line across it and the fading way beyond are as on the game map; no zone line is there. The walkable data stops at y 1498, but the floor runs on to the gate with nothing in the way.',[1004,1496,1096,1616],1),
('auction-house-gold',DR,'The auction house is gold on the game map, so it has no outline, and the floor runs under it. Its oval in the data: x 596 to 672, y 930 to 1140, with front pillars at x 676. The two short pale lines at x 648 are low fences that end on it; they look loose until it is there. Doors _2f3 and _2f4 lie inside it.',[584,920,684,1154],0),
('north-gatehouses',DR,'The two gatehouses of the north gate are gold on the game map: no rooms are drawn behind door _2f7. The street wall is their front at y 519; the terrace itself ends at 512. In the data they cover x 878 to 938 and 956 to 1016, y 462 to 519.',[876,460,1018,524],0),
('gold-street-buildings',D,'The five shops of Gold Street have no outline and plain floor under them. The open tents are tent feet only. In [S] the houses the game map draws at (1000, 660), (1130, 595) and (1215, 1215) are three tents each in the data.',[952,560,1646,1290],0),
('metalworks-scenery',D,'I drew only the outer wall of the Metalworks. The tower, the five tanks, chimneys, round towers, trestles and the inner line of the wall are left to you. The north-west part of the wall, west of x 672, follows the game map, as the data has none there.',[556,560,1516,924],0),
('crane-decks',DR,'Two L-shaped plank decks lead to the crane cabins (doors _2f5 and _2f6). They are walkable, though the game map leaves them out.',[1086,1244,1170,1332],0),
('residential-ends',R,'The two ways to the Residential Area end at x 1218 with an opening. Nothing is drawn past it (E-07).',[1186,716,1236,948],0),
('stairs-seen',D,'Stairs seen: (866-915, 704-742) winding, (928-979, 717-742), (1133-1171, 717-755), (1133-1171, 909-947), (954-992, 909-947), (1040-1073, 754-768), (1040-1073, 896-909), (915-928, 1024-1062), (777-823, 1144-1158) beside a plank ramp, the arc stair (851-978, 1178-1240), (1108-1133, 1062-1088), (1492-1529, 1088-1126) diagonal, (1043-1069, 1216-1280), (1190-1245, 1238-1276) diagonal, (1311-1338, 1280-1305), (1030-1070, 1344-1370), (864-917, 627-640).',[848,626,1530,1372],0),
]
(o/'handoff.json').write_text(json.dumps([dict(id=i,**{'for':f},text=t,applies_to={'box':b},**({'meant':True} if m else {})) for i,f,t,b,m in H],indent=1))
(o/'report.md').write_text('''# Bastok Markets [S], 87/0, r0

There was no feedback and there were no findings.

## What I drew
All the floor on level 0, with walls fitted to the data and simplified the way the game map draws them: the north quarter, the Metalworks crossing, Firewater Circle, Kulatz Bridge, the arc stair, Gold Street with its canal, the lower square and Galkan Bridge. Then the outer wall of the Metalworks, the cliffs and the quays.

## Left out or moved on purpose
- No rooms for gold buildings (R-06): the auction house, the gatehouses, the Gold Street shops.
- The street wall at the north gate stands at the gatehouses' front, y 519, not at the terrace edge, y 512.
- The jogs under 1.5 yalm in the walls of the Metalworks crossing are straightened (W-07).
- Towers, tanks, chimneys, trestles and cranes are for the decorator.
- The drops still listed without a line are buildings, tents, carts, lamps and the walls of gold buildings.
- The free ends that lint lists are ledges that stop beside stairs, and the ends of the cliffs.

## Unsure of
- **Kulatz Bridge.** The brief says nobody reaches it. The home point on it, the open stairs and the false water sheet speak against that, so its lines are at full strength.
- **Galkan Bridge south of y 1498.** The walkable data stops there without a visible reason. I drew it as normal floor up to the shut gate.
- **The court south-west of West Gate and the north-west of the Metalworks wall.** Both come from the game map, not from the data.
- **Crane decks and cabins.** They are walkable but very small. They could go if they read as clutter.
''')

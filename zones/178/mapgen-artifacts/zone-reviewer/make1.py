import json
def new(m,cell,box,ids,where):
    return dict(map=f'178/{m}',role='decorator',cell=cell,box=box,ids=ids,severity='low',category='missing',title='The steps up to the warp platforms are not drawn, on 178/3 and 178/4 they are',
    text="The way up to each warp platform is a flight of steps between two side walls: low, close 3D views show treads and risers on this map as on 178/3 and 178/4. My findings of r0 called it a smooth ramp and asked for it plain on all maps; that was wrong. F-08 asks for stair lines, and one model has one drawing (Z-01). Right: four rm-s-stair lines across each flight, about 4 px apart, between the two sides of the ledge, as stairs.dais-na-1 to -4 on 178/4. The ledges stay, and no line closes the foot. Also in: "+where)
c=lambda i,s,w: dict(id=i,status=s,why=w)
wrong="My finding was wrong. Seen from close by in 3D, the way up has separate treads and risers, so F-08 asks for the stair lines and they stay. The maps that lack them have findings of their own now."
d={"format":"remapster-review-delta/1",
"summary":"The basins now have one colour and a narrow neck on every map, and every warp platform is the same open ledge. My r0 findings against the stair lines on 178/3 and 178/4 were wrong: the platforms have steps. What is left is low: 178/2, 178/5 and 178/15 lack the stair lines that 178/3 and 178/4 have.",
"new":[
 new(2,'E-6',[564,738,588,760],['ledge-1','ledge-2','ledge-3','ledge-4','ledge-5','ledge-6','ledge-7','ledge-8'],'L-6, E-8, L-8, F-5, J-5, F-10, J-10.'),
 new(5,'G-7',[934,820,950,844],['ledge-1','ledge-2'],'I-7.'),
 new(15,'I-7',[1096,884,1118,908],['ledge-1','ledge-2'],'G-10.')],
"changes":[
 c('F001','fixed','All four basins have the pond colour, the same as on the other maps.'),
 c('F002','fixed','All four basins have the pond colour, the same as on the other maps.'),
 c('F003','fixed','All twelve outlines have a round end in the hall, a narrow neck and a wider outer end; side by side with 178/3, 178/5 and 178/15 they read as the same basin.'),
 c('F004','fixed','The water fills the new outlines on all twelve basins, with no gap to the line.'),
 c('F005','fixed','The four closed shapes are gone and the floor shows on both platforms.'),
 c('F006','fixed','Both platforms have the ring open at the way up with its two sides, and the shadow at the foot; it matches 178/5.'),
 c('F007','fixed','The eight inner rings are gone.'),
 c('F008','withdrawn',wrong), c('F009','withdrawn',wrong),
 c('F010','fixed','The four lines are gone and the way up is open. The stair lines that belong there are a new finding.'),
 c('F011','fixed','Both stones are gone; no map of the zone draws them now.')]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
cell=lambda x,y:'ABCDEFGHIJKLMNO'[int((x-64)//128)]+'-'+str(int((y-64)//128)+1)
print([cell(*p) for p in [(576,750),(1472,750),(576,1042),(1472,1042),(763,699),(1285,699),(763,1221),(1285,1221)]],cell(942,832),cell(1106,832),cell(1106,896),cell(941,1280))

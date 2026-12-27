import re,json
d=open('maps/2/drawing.svg').read(); e=open('maps/2/decor.svg').read()
def paths(t):
    return {m[1]:m[2] for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',t)}
b={k:v for k,v in paths(e).items() if k.startswith('basin')}
walls=[k for k,v in paths(d).items() if v in b.values()]
print(len(b),len(walls),walls); assert len(walls)==12
N=[]
def add(m,role,cell,box,ids,sev,cat,title,text): N.append(dict(map='178/%d'%m,role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
col=("The same water basins have two colours in this zone: maps 178/2 and 178/5 fill them with rm-f-pond, this map with rm-f-water. "
 "The data has the same model on all four maps (a sunken basin at the edge of a hall), and the game map gives them one colour. "
 "They are small closed basins, no sea, lake or river, so the greener pond colour is the right one (S-03, Z-01). Right: class rm-f-pond on the four shapes named here; their outlines stay. Also in: ")
add(3,'decorator','F-7',[790,918,856,984],['water-channel-nw','water-channel-ne','water-channel-sw','water-channel-se'],'medium','design','The basins have the river colour here and the pond colour on 178/2 and 178/5',col+'J-7, F-9, J-9.')
add(15,'decorator','J-7',[1302,872,1368,935],['water-alcove-nw','water-alcove-sw','water-alcove-ne','water-alcove-se'],'medium','design','The basins have the river colour here and the pond colour on 178/2 and 178/5',col+'F-7, F-10, J-10.')
where=' It shows at all twelve basins of the map.'
add(2,'cartographer','D-5',[424,596,492,664],walls,'medium','design','The basins are plain wedges here and have a narrow neck on the other maps',
 "On 178/3, 178/5 and 178/15 a basin has a round end in the hall, a narrow neck and a wider outer end, as the game map draws it on this map too. Here the outline is one straight-sided wedge that takes in the banks with their posts on both sides of the neck, so the same basin looks like another thing (Z-01, M-03). The texture shows the dark water narrowing between those banks. Right: the outline goes in along the water at the neck, as ledge-tb6adb on 178/3 does, and keeps its place at the hall's edge."+where)
add(2,'decorator','D-5',[424,596,492,664],sorted(b,key=lambda s:int(s[6:])),'medium','design','The water of the basins is a plain wedge here and has a narrow neck on the other maps',
 "The fills have the same wedge outline as the cartographer's lines round them, for which there is a finding of its own. Right: each fill follows the new outline of its basin, with the round end, the narrow neck and the wider outer end of 178/3, 178/5 and 178/15 (Z-01). The pond colour stays."+where)
common="The warp platform is one model on all maps of this zone: a round platform about 2 yalms up, with a smooth ramp between two low side walls. The five maps draw it in five ways (Z-01). The one drawing that fits them all is the ledge alone: a ring open at the ramp, with the ramp's two sides, the ramp plain and open at its foot. "
add(15,'decorator','I-7',[1068,878,1118,914],['platform-north','platform-north-ramp','platform-south','platform-south-ramp'],'medium','wrong','The two warp platforms are closed shapes in the paper colour, on the other maps open floor',
 common+"Here each is a closed landmark filled with the paper colour, which reads as a thing people walk round, though they walk up the ramp and warp from it. Right: take out these four shapes, so that the floor shows; the cartographer has a finding for the ledge. Also in: H-10 (platform-south).")
add(15,'cartographer','I-7',[1068,878,1118,914],[],'medium','missing','The two warp platforms have no ledge, on the other maps they do',
 common+"Here no wall line stands on the drop, so there is no shadow at its foot either (W-05, H-06); only the decorator's landmark marks the place, and that is to go. Right: draw the ledge round each platform and along both sides of its ramp, as ledge-1 on 178/5, open at the ramp's foot: north platform round (1086, 896) with the ramp to the east, south platform round (962, 1280) with the ramp to the west. Also in: H-10.")
add(2,'decorator','E-6',[558,740,594,790],['teleporter-pad-%d'%i for i in range(1,9)],'low','design','The warp platforms have an inner ring that the other maps do not draw',
 common+"This map has a second, thin ring inside each platform. The game map draws none. Right: leave out these eight rings; the ledges stay as they are.")
add(3,'decorator','F-5',[760,608,808,648],['stairs-warp-nw','stairs-warp-ne','stairs-warp-sw','stairs-warp-se'],'low','wrong','Stair lines on the ramps of the warp platforms',
 common+"This map draws stairs on the ramp. The texture and the height map show an even slope without steps, which is plain floor (F-08). Right: leave out these four sets of stair lines. Also in: J-5, F-11, J-11.")
add(4,'decorator','H-7',[1060,876,1110,916],['stairs.dais-%s-%d'%(a,i) for a in('na','nb','sa','sb') for i in range(1,5)],'low','wrong','Stair lines on the ramps of the warp platforms',
 common+"This map draws stairs on the ramp. The texture and the height map show an even slope without steps, which is plain floor (F-08). Right: leave out these sixteen stair lines. Also in: G-8, H-10, I-9.")
add(5,'decorator','G-7',[932,812,980,852],['warp.west.ramp-foot','warp.west.ramp-top','warp.east.ramp-foot','warp.east.ramp-top'],'low','design','Two lines close the ramp of each warp platform',
 common+"This map draws a line across the foot and the top of the ramp, where people walk up. Right: leave out these four lines. Also in: I-7.")
add(4,'decorator','J-6',[1218,734,1252,766],['stone.north-rock','stone.north','stone.south-rock','stone.south'],'low','design','The standing stones are drawn on this map only',
 "The same standing stone with a sign on it is in the halls of 178/2, for instance at (1004, 981) and (1044, 940), and of 178/3, for instance at (748, 917), and neither map draws it. No game map of the zone shows one. One kind of thing is drawn one way in a zone (Z-01), and what is shown comes from the game map (M-03). Right: leave out the four shapes here. Also in: F-11.")
def cell(x,y): return 'ABCDEFGHIJKLMNO'[int((x-64)//128)]+'-'+str(int((y-64)//128)+1)
for n in N: x=n['box']; print(n['map'],n['cell'],cell((x[0]+x[2])/2,(x[1]+x[3])/2))
for m,pts in {3:[(1223,840),(825,1095),(1223,1210),(1280,630),(768,1410),(1280,1410)],15:[(713,905),(713,1270),(1335,1270),(962,1280)],4:[(845,1024),(980,1280),(1203,1152),(813,1427)],5:[(1105,832)]}.items(): print(m,[cell(*p) for p in pts])
json.dump({"format":"remapster-review-delta/1","summary":"The five maps fit together: titles and exit names agree, both passages from 178/2 are open, and no floor is on two maps. What does not fit is how two repeated things are drawn: the water basins have two colours and different outlines, and the warp platform is drawn in five ways.","new":N,"changes":[]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)

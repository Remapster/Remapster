import json,re
t=open('maps/4/drawing.svg').read(); W=dict(re.findall(r'<path id="(wall-\d+)"[^>]* d="([^"]+)"',t))
def pts(d): return [tuple(map(float,p)) for p in re.findall(r'[ML](-?[\d.]+),(-?[\d.]+)',d)]
C=[(x,y) for y in (730,1066,1114,1444) for x in (928,992,1056,1120)]+[(928,858),(992,858),(1056,1318),(1120,1318),(1254,864),(1254,928),(794,1248),(794,1312)]
ids=set()
for x,y in C:
    b=[k for k,d in W.items() if sum(abs(p[0]-x)<=22 and abs(p[1]-y)<=22 for p in pts(d))>=8]
    print((x,y),b); ids|=set(b)
ids=sorted(ids,key=lambda s:int(s[5:]))
N=[]
def add(m,role,cell,box,i,sev,cat,title,text):
    N.append(dict(map=f'178/{m}',role=role,cell=cell,box=box,ids=i,severity=sev,category=cat,title=title,text=text))
    c='ABCDEFGHIJKLMNO'[int(((box[0]+box[2])/2-64)//128)]+'-'+str(int(((box[1]+box[3])/2-64)//128)+1); assert c==cell,(cell,c)
add(1,'cartographer','F-11',[786,1353,824,1389],['wall-17','wall-38'],'medium','design','The two basins are brown pits here and water on the four other maps that have them',
 "The basin at the edge of a great hall is one model in this zone: a sunken channel with a round end in the hall, a neck between posts and a grille at the far end. 178/2, 178/3, 178/5 and 178/15 draw it as water with a narrow neck; here it has data-pit and the brown fill, and a plain straight-sided outline (Z-01). The game map draws the outline with a narrow neck on this map too, but tints it blue only on the other four. One kind of thing has one style, so this map follows them. Right: take data-pit off both lines, and let each outline go in at the neck, as on 178/2 at (451, 630), at this map's smaller scale. The decorator has a finding for the water. Also in: J-11.")
add(1,'decorator','F-11',[786,1353,824,1389],[],'medium','missing','The two basins have no water here, on the four other maps that have them they do',
 "178/2, 178/3, 178/5 and 178/15 fill the same basins with rm-f-pond (Z-01). Here they are brown, from the pit mark on wall-17 and wall-38, which the cartographer is to take off. Right: fill both basins with rm-f-pond, following the cartographer's new outlines point for point. Also in: J-11.")
add(1,'cartographer','E-5',[584,652,614,680],['wall-1','wall-23','wall-21','wall-41','wall-49'],'medium','wrong','The shut side ways of the five entrance halls look open here, on 178/2 they are closed and pale',
 "Opposite the way on into the zone, each entrance hall has a doorway with a carved slab in it that fills it from side to side, and a short stub of floor behind. It is the same in the two entrance halls of 178/2, in 3D as well, and the doors list has no door there on either map. 178/2 draws the hall's wall straight past it and the stub behind with data-unreached. Here the wall is open and the stub has full lines, so a player would try to walk in (Z-01, F-03). The game map draws none of them. Right: close the hall's wall across the doorway and put data-unreached=\"1\" on the lines of the stub, as on 178/2 at (698, 1408), in all five halls. Also in: K-5, D-11, L-11, G-11.")
add(2,'decorator','C-4',[296,448,384,536],[],'medium','missing','The steps from 178/1 stop at the passage, though they go on up here',
 "At both passages to 178/1 one flight of steps climbs from there into this map. 178/1 draws its half with stair lines, up to about 7 yalms. Here the floor goes on up from 8 to 16 yalms, with steps, round the bend to about x 384, and no stair lines show (F-08, Z-01). A 3D view from (345, 512), yaw 90, shows treads and risers. Right: rm-s-stair lines across the way from the passage at y 448 round the bend to about x 384, turned with the bend as stairs-west on 178/1 is, 4 to 6 px apart. Also in: M-4, from the passage at y 448 to about x 1664.")
add(15,'decorator','H-9',[966,1030,1082,1146],['ramp-foot'],'medium','missing','The spiral way has steps, drawn on 178/1 and not here',
 "The spiral is one stairway that goes down from 178/1 into this map. 178/1 draws stair lines on its part (stairs-spiral). Here the same steps go on, in 3D from (1062, 1095), yaw 10, with clear treads and risers, and the way is plain (F-08, Z-01). Right: rm-s-stair lines from the middle ring to the outer wall, turning with the way, from ramp-foot at the west round the south and east side up to ledge-tec311 at the north, 4 to 6 px apart at the middle of the way.")
add(4,'cartographer','G-6',[908,710,948,758],ids,'low','design','The small side rooms are crosses here and round on 178/1',
 "The small room off a corridor is one model on this map and 178/1. The game map draws it round on both. 178/1 has a simple shape with eight sides; this map has a cross with twelve corners (Z-01, W-07). The floor in the texture is a cross with rounded corners, between the two. Right: the eight-sided outline of 178/1, for instance at (948, 1104) there, at this map's scale, with the opening as it is. It shows at all of the small rooms of this map.")
o=lambda i,w: dict(id=i,status='open',why=w)
json.dump({"format":"remapster-review-delta/1",
"summary":"178/1 fits the other maps in names, exits, passages and heights. Its basins, the shut side ways of its entrance halls and its small rooms are drawn otherwise than on the other maps. Two flights of steps that lead from it to 178/2 and 178/15 are drawn on 178/1 only.",
"new":N,"changes":[
o('F012','Not a duplicate of F007: that one was about an extra inner ring, which is gone; this one is about stair lines that are missing. The flights up to the platforms still have none.'),
o('F013','Not a duplicate of F010: that one was about two lines that closed the way up, which are gone; this one is about stair lines that are missing. The flights up to the platforms still have none.'),
o('F014','Not a duplicate of F005: that one was about closed shapes in the paper colour, which are gone; this one is about stair lines that are missing. The flights up to the platforms still have none.')]},
open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
print(ids)

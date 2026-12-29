import json,re
def cells(l):
    r=[]
    for x,y in l:
        c='ABCDEFGHIJKLMNO'[(x-64)//128]+'-'+str((y-64)//128+1)
        if c not in r: r.append(c)
    return r
def cell(b): 
    x=(b[0]+b[2])/2;y=(b[1]+b[3])/2
    return 'ABCDEFGHIJKLMNO'[int((x-64)//128)]+'-'+str(int((y-64)//128)+1)
new=[]
def add(m,role,box,ids,sev,cat,title,text):
    new.append(dict(map=f'74/{m}',role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
def walls(m,doors):
    out=[]
    for i,d in re.findall(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]+)"',open(f'maps/{m}/drawing.svg').read()):
        p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',d)]
        if any(abs(x-a)<=13 and abs(y-b)<=13 for x,y in p for a,b in doors): out.append(i)
    return out
P=lambda l:', '.join(f'({x}, {y})' for x,y in l)
std=('Z-01 wants one drawing for one landmark. Take the one of 74/5, which shows both kinds the game has: a low, stepped one with slim columns, and a high one with a thick round post at each corner. The low one, without posts (north-east-hall.platform and north-east-hall.disc there): a 20 by 20 px square, rm-f-paper rm-s-building, with a circle of r 5 in it, rm-f-paper rm-s-decoration. The high one, with posts: the same, and four dots of r 3, rm-f-ink, 8 px left and right of and above and below the middle, at the corners (as centre-hall.pillar-1 to -4 there). ')
t1=[(832,960),(1088,960),(832,1216),(1088,1216)]
add(1,'decorator',[822,950,1098,1226],[f'teleporter-{k}-{p}' for k in('nw','ne','sw','se') for p in('base','pad')],'medium','design','Platforms with the blue disc are drawn otherwise than on the other maps',
 'The four platforms at '+P(t1)+' are octagons with a circle. The same platform is a square with a circle on 74/4, 74/5 and 74/6, two rings on 74/7, and not drawn on 74/2 and 74/3. '+std+'All four here have posts: the 3D view shows a thick round post at each corner.')
h2=[(896,896),(1152,896),(896,1152),(1152,1152)]
add(2,'decorator',[886,886,1162,1162],[],'medium','missing','The five platforms with the blue disc are not drawn',
 'The texture and the 3D view show a raised platform with a blue disc in the middle of each hall, at '+P(h2)+', and in the crossing at (1024, 1024). Here they are missing, while 74/1, 74/4, 74/5, 74/6 and 74/7 draw the same platforms. '+std+'The four in the halls are without posts, the one in the crossing has posts.')
add(3,'decorator',[950,1014,970,1162],[],'medium','missing','The three platforms with the blue disc are not drawn',
 'The texture and the 3D view show a raised platform with a blue disc at (960, 1024), (960, 1088) and (960, 1152). Here they are missing, while 74/1, 74/4, 74/5, 74/6 and 74/7 draw the same platforms. '+std+'Those at (960, 1024) and (960, 1152) have posts, the one at (960, 1088) has none.')
add(4,'decorator',[950,886,1098,1162],[f'platform-{k}{s}' for k in('north','northeast','south','southwest') for s in('','-disc')]+[f'platform-{k}-post-{n}' for k in('northeast','southwest') for n in range(1,5)],'low','design','Platforms have a thin brown outline and no paper inside',
 'The shapes and the choice of which two have posts are right. But the squares are rm-s-decoration with no fill, and the posts rm-f-ink_deco, while 74/5 and 74/6 draw the same platforms with a dark outline and paper inside (L-01, Z-01). Give the squares rm-f-paper rm-s-building, the circles rm-f-paper rm-s-decoration with r 5, and the posts rm-f-ink, as on 74/5.')
add(6,'decorator',[1014,790,1034,938],['platform-north','platform-north-disc','platform-great-disc'],'low','design','North platform lacks its posts, and both discs have the dark line',
 'In the 3D view the platform at (1024, 800) has a thick round post at each corner, like the one in the middle of 74/5 (centre-hall.pillar-1 to -4) and two on 74/4; here it looks the same as platform-great, which has none. Add four dots of r 3, rm-f-ink, at (1016, 792), (1032, 792), (1032, 808) and (1016, 808). Both discs are rm-s-building with r 6; on 74/5 they are rm-f-paper rm-s-decoration with r 5.')
add(7,'decorator',[951,855,1097,1043],[f'teleporter-{k}{s}' for k in('north','west','east','hall-west','hall-east') for s in('','-inner')],'medium','design','Platforms with the blue disc are drawn as two rings',
 'The five platforms at (1024, 864), (960, 928), (1088, 928), (981, 1034) and (1066, 1034) are two rings. In the game they stand on a square base, and 74/4, 74/5 and 74/6 draw them so. '+std+'Those at (960, 928), (1088, 928) and (1066, 1034) have posts; those at (1024, 864) and (981, 1034) have none. In the great hall keep the squares clear of the walls and of the arrows drop-west and drop-east.')
col='74/5 and 74/6 draw the columns of the halls and chambers as small circles, rm-f-paper rm-s-decoration: r 6 for the wide column with a ring round its foot, and 74/5 r 4 for the plain one. '
r1=[(896,896),(896,1024),(1024,1024),(1152,1024),(768,1152),(896,1152),(1024,1152),(1024,1280)]; p1=[(1024,896),(768,1024),(1152,1152),(896,1280)]
o1=['wall-ta46e2','wall-td0bf3','wall-t404e4','wall-t2ac73']
add(1,'decorator',[762,890,1158,1286],[],'low','missing','Columns in the middle of the chambers are missing',
 col+'Here eight wide ones are missing, at '+P(r1)+'. The four plain ones, at '+P(p1)+', are the cartographer\'s small octagons today; that role is asked to take them out, so draw them as circles of r 4.')
add(1,'cartographer',[762,890,1158,1286],o1,'low','design','Four columns are drawn as small dark octagon walls',
 'At '+P(p1)+' a plain column is a closed wall of 6 px, which reads as a black dot. 74/5 has the same column at (960, 896) as a light circle by the decorator (Z-01). Take out these four walls and close the floor under them; the decorator is asked to draw the columns.')
r2=[(x+a,y+b) for x,y in h2 for b in(-18,18) for a in(-18,18)]
add(2,'decorator',[872,872,1176,1176],[],'low','missing','The columns in the four halls are missing',
 col+'Each hall here has four wide ones round its platform, as the halls of 74/5 have: '+P(r2)+'.')
r3=[(x,y) for y in(928,1248) for x in(864,928,992,1056)]+[(1088,1024),(832,1152)]
add(3,'decorator',[762,922,1158,1254],[],'low','missing','The columns in the halls and chambers are missing',
 col+'Here all are missing. Wide ones: '+P(r3)+'. Plain ones: (768, 1088) and (1152, 1088).')
r4=[(992,800),(1056,800),(864,992),(864,1056),(1184,992),(1184,1056),(992,1248),(1056,1248),(960,1024),(1088,1024)]
add(4,'decorator',[858,794,1190,1254],[],'low','missing','The columns in the halls and chambers are missing',
 col+'Here ten wide ones are missing: '+P(r4)+'.')
thr=('On 74/1, 74/4, 74/5 and 74/6 every doorway is a short neck about 5 px long and 8 px wide between two spaces that stand apart: at (1024, 864) of 74/4, wall-t62722 ends at y 861 and wall-tc7041 goes on at y 866. The floor of the data and the texture show the same neck here. On this map a doorway is a gap in one single line, so the same building looks drawn by another hand (Z-01; the true shape is that of the data, M-03). ')
d2=[(992,896),(1024,928),(1152,992),(1120,1024),(1056,1152),(1024,1120),(896,1056),(928,1024),(1024,992),(1056,1024),(1024,1056),(992,1024)]
d3=[(896,992),(1024,992),(864,1088),(1056,1088),(896,1184),(1024,1184),(800,1024),(832,1056),(928,1024),(1056,1024),(1120,1024),(768,1056),(1152,1056),(928,1088),(992,1088),(768,1120),(1152,1120),(1088,1120),(800,1152),(864,1152),(992,1152),(1120,1152)]
d7=[(992,864),(1056,864),(960,896),(1088,896),(1024,896),(1024,960)]
for m,d,b in((2,d2,[884,884,1164,1164]),(3,d3,[756,985,1164,1191]),(7,d7,[948,852,1100,967])):
    add(m,'cartographer',b,walls(m,d),'medium','design','Doorways are gaps in one line, not the short necks of the other maps',
     thr+f'Draw the neck at each of the {len(d)} doorways, 8 px wide, and end the floors on either side at it: '+P(d)+'.')
add(1,'cartographer',[948,857,972,999],[f'wall-{n}' for n in range(2,8)],'low','design','Three doorways of the north corridor are gaps in one line',
 'At (960, 864), (960, 928) and (960, 992) the doorway is two stubs across the corridor, while every other doorway of this map is a short neck about 5 px long, as on 74/4, 74/5 and 74/6 (Z-01). The texture shows the same neck at these three. Draw them like the one at (896, 1056), and keep the openings.')
d5=re.findall(r'<path id="(wall-[^"]+)"',open('maps/5/drawing.svg').read())
add(5,'cartographer',[884,820,1164,1230],[i for i in d5],'low','correctness','Doorways are narrower than on the other maps',
 'The necks are 6 px wide between the middles of their walls, so only about 3 px of floor shows. On 74/4 and 74/6 the same doorway is 8 px, on 74/1 it is 9. The floor of the data is about 8.5 px wide there, at (992, 1024), (1056, 1024) and (1024, 864). Move the two sides of each neck apart to 8 px and leave the rest of these walls as it is.')
for m,b,n in((3,[884,1078,1035,1098],[f'stair-{s}-{k}' for s in('west','east') for k in range(1,6)]),(5,[1014,886,1034,1164],[f'{s}-stairs.tread-{k}' for s in('north','south') for k in range(1,7)])):
    add(m,'decorator',b,n,'low','correctness','Stairs are wider than on the other maps',
     'The lines are 20 px long and nearly touch the corridor walls. The same flight is 12 px wide on 74/2, 74/4 and 74/7 and 14 px on 74/1, and the steps in the texture are about 14 px wide between the side strips (Z-01, F-08). Make the lines 14 px long, about the middle of the corridor.')
add(2,'decorator',[843,1190,1205,1252],['one-way-southwest','one-way-southeast'],'low','design','Only one side of each balcony has its red arrow',
 'In both south halls the ledge drops to the lower floor on the west and on the east side of the round balcony, but only the west side has an arrow. 74/7 has the same ledge and an arrow on each side, drop-west and drop-east (Z-01, E-09). Add the mirrored arrows on the east side, crossing the ledge at about (932, 1212) and (1188, 1212).')
spots=[t1,h2+[(1024,1024)],[(960,1024),(960,1088),(960,1152)],[(1024,960),(1088,896),(1024,1088),(960,1152)],[(1024,800),(1024,928)],[(1024,864),(960,928),(1088,928),(981,1034),(1066,1034)],r1,p1,r2,r3+[(768,1088),(1152,1088)],r4,d2,d3,d7,[(960,864),(960,928),(960,992)],[(1024,864),(992,1024),(1056,1024),(960,864),(1088,864),(928,896),(896,928),(1024,928),(1024,1120),(1152,1120),(1120,1152),(960,1184),(1088,1184),(1024,1184),(992,832),(1056,832),(992,1216),(1056,1216)],[(896,1088),(1024,1088)],[(1024,896),(1024,1152)],[(860,1212),(932,1212),(1116,1212),(1188,1212)]]
assert len(spots)==len(new)
for f,l in zip(new,spots):
    c=cells(l); f['cell']=c[0]; f['text']=f['text'].strip()+(' Also in: '+', '.join(c[1:])+'.' if c[1:] else '')
# id check
for f in new:
    m=f['map'][-1]; s=open(f'maps/{m}/drawing.svg').read()+open(f'maps/{m}/decor.svg').read()
    miss=[i for i in f['ids'] if f'id="{i}"' not in s]
    print(f['map'],f['role'],f['cell'],f['severity'],len(f['ids']),miss,f['title'])
json.dump({"format":"remapster-review-delta/1","summary":"The seven maps do not meet on foot: no passage was found, and the game map closes the walls at every end. Names, titles and outlines agree with each other and with the game map. What differs is the hand: the same platforms, columns, doorways and stairs are drawn in several ways, and on 74/2 and 74/3 the platforms are missing.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)

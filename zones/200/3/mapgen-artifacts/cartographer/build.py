import re,json
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def D(p,z=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
wt=P("704,986 722,986 733,997 739,997 750,986 782,986 794,974 794,960")
wr=P("806,960 806,974 818,986 896,986")
wb=P("704,998 717,998 729,1010 743,1010 755,998 787,998 798,987 802,987 813,998 896,998")
cn=P("896,986 911,986 919,989 926,991 931,988 930,983 924,974 922,964 923,954 927,949 931,949 934,955 935,972 938,977 946,979 962,979 969,982 974,987 980,977 986,971 986,938 989,928 992,916 992,906 990,894 992,880 996,872 1004,865 1014,862 1024,861 1041,864 1050,871 1056,880 1058,893 1057,905 1056,916 1059,926 1062,938 1062,960")
ci=P("1050,960 1050,936 1046,931 1036,928 1009,928 1002,931 998,937 998,974 1006,979 1010,986 1011,998 1009,1006 999,1011 998,1035 1005,1039 1012,1046 1016,1051 1013,1060 1006,1070 996,1079 990,1084 984,1084 975,1080 969,1072 975,1064 982,1060 989,1059 992,1055 990,1048 986,1040 986,1010 987,1001")
cs=P("987,1001 978,1003 961,1005 944,1003 940,1007 933,1010 921,1011 914,1010 908,999 896,998")
en=P("1062,960 1062,986 1102,986 1114,974 1114,922 1166,922 1178,910 1178,886 1180,886 1180,881")
em=P("1188,881 1188,886 1190,886 1190,915 1171,934 1126,934 1126,974 1138,986 1154,986")
es=P("1050,960 1050,998 1107,998 1118,987 1122,987 1133,998 1154,998")
rn=P("1154,986 1154,962 1214,962 1214,986")
rs=P("1154,998 1154,1022 1214,1022 1214,998")
xn=P("1214,986 1234,986 1254,1006 1254,1031 1261,1031 1261,1050 1280,1050")
xs=P("1214,998 1230,998 1242,1010 1242,1031 1235,1031 1235,1050 1202,1050 1202,1062 1280,1062")
fr=P("1180,881 1160,881 1160,834 1208,834 1208,881 1188,881")
B='rm-s-wall_built';N='rm-s-wall'
g=[]
def group(i,name,floors,walls,ctx=()):
    o=['<g id="%s" data-name="%s">'%(i,name)]
    for k,(c,p) in enumerate(floors): o.append('<path id="floor-%s-%d" class="%s" data-layer="floor-L0" d="%s"/>'%(i,k+1,c,D(p,1)))
    for k,p in ctx: o.append('<path id="context-%s" class="rm-f-floor_built" data-layer="context" d="%s"/>'%(k,D(p,1)))
    for k,c,p in walls: o.append('<path id="%s" class="%s" data-layer="walls" d="%s"/>'%(k,c,D(p)))
    g.append('\n'.join(o+['</g>']))
FB='rm-f-floor_built';FF='rm-f-floor_field'
group('west-corridor','West corridor',[(FB,wt+wr+wb[::-1])],
 [('wall-t1eed8',B,wt),('wall-t3484d',B,wr),('wall-tbda8f',B,wb)],
 [('west',P("704,986 664,986 664,998 704,998")),('north',P("794,960 794,928 806,928 806,960"))])
group('cave','Cave',[(FF,cn+ci+cs[1:])],
 [('wall-t16de5',N,cn),('wall-tad003',N,ci),('wall-tca6a9',N,cs),('wall-spur',N,P("987,1001 991,991"))])
group('east-corridor','East corridor',[(FB,en+em+P("1214,986")+xn[1:]+xs[::-1]+es[::-1])],
 [('wall-tfbced',B,en),('wall-te0cd9',B,em),('wall-t5b77d',B,es),('wall-tb3b97',B,xn),('wall-t2c8d8',B,xs)],
 [('east',P("1280,1050 1312,1050 1312,1062 1280,1062"))])
group('side-rooms','Side rooms',[(FB,rn),(FB,rs)],
 [('wall-tf78a2',B,rn),('wall-side-south',B,rs)]
 +[('wall-side-%s%d'%(n,k+1),B,[(a,y),(b,y)]) for n,y in(('n',986),('s',998)) for k,(a,b) in enumerate(((1154,1164),(1172,1196),(1204,1214)))]
 +[('wall-side-mid-n',B,P("1185,962 1185,986")),('wall-side-mid-s',B,P("1185,998 1185,1022"))])
group('furnace-room','Furnace room',[(FB,P("1160,834 1208,834 1208,881 1160,881"))],[('wall-tcc09d',B,fr)])
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(g)+'\n</svg>'))
H=[
("side-room-walls",["decorator","reviewer"],"The wall between the two side rooms on each side of the corridor is about 6 px thick in the data; it is drawn as one line in its middle, as on the game map. The walls between rooms and corridor, 2 px thick, are one line too. The four archways have their true width, about 3 yalm.",[1150,958,1218,1026]),
("east-passage",["decorator","reviewer"],"Drawn open to 200/14, as the brief gives a passage there and the walkable data runs on. The zone's geometry shows a brick wall across it, and the game map closes it: a known difference.",[1264,1044,1314,1068]),
("north-passage",["decorator","reviewer"],"Drawn open to 200/2: the metal door _5k9 stands across the whole width. The game map closes it.",[790,924,810,964]),
("left-out",["decorator","reviewer"],"Left out on purpose: the thin rock pillar at (946, 991), about 3 by 2 px, the rock fold inside the big chamber at (1052, 896), a slope of the wall and no drop people meet, and the furnace, its pillars and the hole in the ceiling at (1206, 1056).",None),
("furnace-room-door",["decorator","reviewer"],"The furnace room is floor with walls and no room outline: the brief lists no room here. The wall is open only at door _5kr, 3 yalm wide, narrower than the corridor before it.",[1156,830,1212,886]),
("stairs",["decorator"],"Stairs or steps seen, drawn as plain floor: x 845 to 896 at y 986 to 998, climb east-west; x 1050 to 1062 at y 960 to 984, climb north-south; x 1064 to 1082 at y 986 to 998, east-west; x 1114 to 1126 at y 934 to 954, north-south; x 1128 to 1148 at y 922 to 934, east-west. Past the west passage a stair goes up on 200/2.",None)]
out=[]
for i,f,t,b in H:
    e={"id":i,"for":f,"text":t}
    e["applies_to"]={"box":b} if b else {"box":[704,834,1280,1084]}
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
s=open('out/drawing.svg').read()
n={'floor':0,'wall':0}
def f(m):
    k=m[1]
    if k.startswith('wall-t'): return m[0]
    t='wall' if k.startswith('wall') else 'floor'
    n[t]+=1
    return '<path id="%s-%d"'%(t,n[t])
open('out/drawing.svg','w').write(re.sub(r'<path id="([^"]+)"',f,s))

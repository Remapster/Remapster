import json
def cell(b):
    x,y=(b[0]+b[2])/2-64,(b[1]+b[3])/2-64
    return 'ABCDEFGHIJKLMNO'[int(x//128)]+'-%d'%(y//128+1)
new=[]
def add(m,role,box,ids,sev,cat,title,text):
    new.append(dict(map=f'259/{m}',role=role,cell=cell(box),box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
add(1,'cartographer',[1684,1336,1724,1368],['ledge-tfe737'],'high','correctness','The passage to map 15 is closed at the east chamber',
 'ledge-tfe737 runs across the end of the way at x 1717, so the east chamber reads as a dead end. In the game the way goes on: door _77s stands at (1720, 1352), and mg view with --of zone shows the walkway running straight on through it into the west walk of map 15 (its door end is about (716, 960) there). passages.json misses this one. Right: open the end between y 1343 and 1361 and let a short piece of floor run on in context, as at the two other passages of this map (E-01, E-02). Map 15 has its own finding for the other side.')
add(15,'cartographer',[716,948,736,972],['wall-t6cbca'],'high','correctness','The passage to map 1 is closed at the west walk',
 'wall-t6cbca runs down x 724 from y 928 to 992 and closes the west walk, which so reads as a dead end. In the game the walk goes on west through door _77s into the east chamber of map 1; mg view with --of zone shows it open from both sides. Right: break the line between y 951 and 969, keep it on both sides of the way, and let a short piece of floor run on west in context (E-01, E-02). Map 1 has its own finding for the other side.')
add(3,'cartographer',[704,836,964,970],['floor-19','wall-20','wall-21','wall-22','wall-23'],'high','missing','The north chamber and its corridor are on no map',
 'The game map of this map draws a chamber north of the walk, round (768, 896), with a corridor east to x 960 that ends in stairs. Here the way only fades out at y 915, and no other map has the chamber. It is in the game: mg view with --of zone from (768, 990) north and from (780, 896) east shows the chamber, the corridor and the stairs. The walkable floor lacks it only because the cut gives it to no map. Map 5 had the same case with its south room at (1088, 1184) and draws it. Right: draw it as map 5 does: the chamber floor about x 735 to 801 and y 863 to 929, the walk joined to its south side, the corridor about y 887 to 905 to x 960, the outer wall about x 712 to 824 and y 840 to 952, narrow at the doorway near y 960. The way is then no passage, so floor-19 leaves context. Check the edges in mg view and on the game map.')
add(3,'decorator',[704,836,964,970],[],'medium','missing','Water and stairs of the north chamber',
 'Goes with the cartographer\'s finding on the north chamber. The game map draws water round that chamber as round every other, and stairs at the east end of its corridor, about x 928 to 960. Right: fill the water between the chamber floor and its outer wall, and draw the stairs like stair.south-room-1 to -6 on map 5. The water beside the walk now ends open at y 951; it should end at its wall.')
add(5,'cartographer',[1244,1170,1284,1198],['ledge-18'],'medium','correctness','The stairs of the south room end at a wall',
 'ledge-18 closes the corridor at x 1280, right behind the stairs. Maps 2 (at 558, 768) and 15 (at 1215, 1216) have the same corridor with the same stairs, and leave it open and fading out. In mg view the stairs climb on past the edge here too. Right: open the end between y 1175 and 1193 and let a short piece of floor run on in context, as on maps 2 and 15 (E-01, Z-01).')
add(15,'decorator',[724,904,1092,1272],['ground.west','ground.garden','ground.platform'],'medium','wrong','The water round the walks is drawn as brown rock',
 'ground.west, ground.garden and ground.platform have rm-f-rock. All 14 other maps draw this same ground beside the walks as water, with rm-f-water, and the game map gives it the same green on this map as on them. The texture map has the same dark surface here as on map 5, for instance. A player who comes from map 1 would take it for another kind of place. Right: the same three shapes as water, rm-f-water on the water layer (Z-01, S-03). The four planted beds bed.nw, bed.ne, bed.sw and bed.se are right: the plants are in the texture.')
std=' The target for the whole zone is the drawing that maps 3, 6, 7, 9, 11 and 12 have: rm-f-paper rm-s-building on landmarks, one bar on each side of the way, about 39 px long and 8 px thick, the way between them open.'
G={1:[(1400,712),(1784,1096)],2:[(992,640),(1376,768),(1376,1024),(1376,1280),(992,1408)],4:[(576,768),(576,1024),(576,1280),(960,640),(960,1408),(1344,1024),(1472,640),(1472,1408)],10:[(960,640),(1344,768),(1344,1280)]}
for m,g in G.items():
    x,y=g[0]; t='The game map draws a bar across each gate to another map, and the maps on the other side of these gates have it. This map has none, at: '+', '.join(map(str,g))+'.'
    if m==2: t+=' At (992, 640) the game map of this map has none, but it is the gate that map 6 shows at (980, 1425), so it gets one too.'
    if m in(1,10): t+=' The sides of the way past the gate are plain lines here and dashed on the other maps, because a gate lies over the way; look whether they are dashed once the bars stand.'
    add(m,'decorator',[x-50,y-50,x+50,y+50],[],'medium','missing','The gates to the other maps have no bars',t+std+' (L-01, Z-01)')
D={5:([960,672],['gate.north-chamber','gate.west-chamber','gate.north-east-walk','gate.east-chamber'],'solid dark bars, rm-f-ink, 6 px thick'),
 8:([1056,768],['gate-west','gate-southwest','gate-north'],'solid brown bars, rm-f-ink_deco, without an outline'),
 13:([652,568],[f'gate-{n}-gate-{k}' for n in('north','northeast','west','southwest','southeast') for k in(1,2)],'solid dark bars, rm-f-ink, 6 px thick'),
 14:([1032,764],['gate-northwest-1','gate-northwest-2','gate-north-1','gate-north-2','gate-west-1','gate-west-2'],'solid dark bars, rm-f-ink, 6 px thick and only 31 px long')}
for m,((x,y),ids,how) in D.items():
    add(m,'decorator',[x-50,y-50,x+50,y+50],ids,'medium','design','The gate bars are drawn in another way than on the other maps',
     f'The gates to the other maps are {how}. One gate stands on two maps, and it should look the same on both.'+std+' Change the bars named here to that. (L-01, Z-01)')
add(4,'cartographer',[820,1012,972,1164],['wall-t41b74','wall-t47797','wall-tcf746','wall-t8141e'],'low','design','Only this map draws the four corner pillars of its hall',
 'wall-t41b74, wall-t47797, wall-tcf746 and wall-t8141e are the corner pillars of the hall, 16 px squares standing in the water. The same pillars are in walls.svg of every other map with such a hall (1, 2 and 5 to 15), and none of them draws them; nor does the game map. Right: take out these four, so that the halls look alike (Z-01, W-08).')
add(4,'cartographer',[1284,580,1404,700],[],'low','design','The way that crosses below is paler than on map 13',
 'Where the way of map 13 crosses under this map\'s walk, at (1344, 640) and again at (1344, 1408), its sides are pale lines over the whole basin. Only the piece under the walk is covered. Map 13 draws the same two crossings with solid sides beside the bridge and dashes only under it. Right: solid sides within the basin, dashed under the walk, and the fade only past the basin\'s wall (F-07, Z-01).')
json.dump({"format":"remapster-review-delta/1","summary":"The 15 maps fit together well: names, scale, walls and all 27 gate passages between two maps in passages.json agree and are open on both sides. A further passage, between maps 1 and 15, is closed on both, and the north chamber of map 3 is on no map. The gates are drawn in three ways or left out, and map 15 shows its water as rock.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
p=json.load(open('passages.json'))['passages'];print(len([q for q in p if 0 not in q['maps']]))
for n in new: print(n['map'],n['role'],n['cell'],n['box'],n['severity'],n['title'])
import re
for n in new:
    s=open('maps/'+n['map'][4:]+'/map.svg').read()
    for i in n['ids']:
        if f'id="{i}"' not in s and f'id="{i}"' not in open('maps/'+n['map'][4:]+'/drawing.svg').read()+open('maps/'+n['map'][4:]+'/decor.svg').read(): print('NO ID',n['map'],i)

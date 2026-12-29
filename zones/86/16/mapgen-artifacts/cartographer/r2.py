import json,re
s=open('out/drawing.svg').read(); old=open('previous/drawing.svg').read()
line=lambda t,i: re.search(r'<path id="%s".*?/>'%re.escape(i),t).group(0)
for i in ['floor-1','wall-t87797','wall-t56eee','wall-t50a96']: s=s.replace(line(s,i),line(old,i))
w=lambda i,p,x='':'<path id="%s" class="rm-s-wall" data-layer="walls"%s d="M%s"/>'%(i,x,' L'.join(p.split()))
s=s.replace(line(s,'wall-1'),'\n'.join([
 w('wall-6',"1029,1304 1034,1307 1036,1312"),
 w('wall-1',"1036,1312 1030,1314 1025,1319 1027,1325 1031,1331 1038,1336 1044,1338 1050,1343 1056,1343 1064,1340 1072,1338 1081,1332 1087,1318 1085,1311 1080,1304 1074,1300 1069,1298 1059,1299 1053,1296",' data-unreached="1"'),
 w('wall-7',"1053,1296 1050,1289 1050,1284")]))
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='dips-plain-floor': e['text']=e['text'].replace(" The same goes for the two side caves there: floor, no water.","")
    if e['id']=='holes-left-out': e['text']="All six dark holes in the rock at the three dips are left out on purpose, and the wall runs straight past them, as on the game map and on the zone's other maps (F004). Two of them, near (918, 1056) and (1057, 1046), were drawn in r1 for F001: the height map shows level floor in them with no step over 1 yalm at the mouth, so people can perhaps walk in. The burrows high in the hall's walls and the four small ledges about 4 yalm up are left out too."
    if e['id']=='lake-water': e['text']=e['text'].replace("the rock wall (wall-1, wall-2)","the rock wall (wall-6, wall-1 and wall-7; wall-2 at the small lake)")+" The wall round the flooded cave, wall-1, is pale on purpose (F-03); beside the hall, wall-6 and wall-7 keep their strength."
    if e['id']=='lake-pillars': e['text']="Three rock pillars stand in the large lake, from bed to ceiling. The drawing leaves them out, as the game map does."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F004","reply":"fixed","text":"The wall and floor-1 pass both mouths again, as in r0 and on the zone's other maps. Please note that this undoes F001, which the brief lists as settled, so please decide between the two for the whole zone. One point of the finding does not match the data: the walkable floor lacks these two holes under the dip's water flag, so that does not prove they are out of reach. The height map has level floor there at -12.4, beside -11.6 in the dip, with no step over 1 yalm, and the 3D shows a mouth higher than a person. If people do walk in, F-02 would ask for them on all the maps named here. I have not tested it in the game.","changed":["floor-1","wall-t87797","wall-t56eee","wall-t50a96"]},
{"id":"F005","reply":"fixed","text":"wall-1 is now only the wall round the flooded cave, marked data-unreached. The two short pieces between the hall and the cave's mouth are wall-6 and wall-7, at full strength. The small lake's nook, wall-2, is as it was.","changed":["wall-1","wall-6","wall-7"]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a,b=r.index('# Everbloom'),r.index('## Drawn')
r="""# Everbloom Hollow, 86/16, round r2

There were no remarks from the editors.

## Changed in r2
- F004, fixed: the wall runs straight past the two holes at the dips near (936, 1043) and (1069, 1064), as on the zone's other maps. This undoes F001 from r1.
- F005, fixed: the wall round the flooded cave in the south is pale. The wall beside the hall keeps its strength.

## To decide
- F001 and F004 ask for opposite things. The height map has level floor in both holes with no step over 1 yalm at the mouth, so people can perhaps walk in; the data's walkable floor leaves them out under a water flag. Whichever holds should hold for the whole zone.

"""+r[b:]
r=re.sub(r'- Four of the six side holes.*?, the burrows,','- All six side holes at the dips, the burrows,',r)
r=r.replace("- It does not show the two side caves (F001).\n","").replace("the decorator is told of them","F006 asks the decorator for the same").replace("- Whether the pillars should show.\n","- Whether people can walk into the two holes of F001 and F004.\n")
open('out/report.md','w').write(r)

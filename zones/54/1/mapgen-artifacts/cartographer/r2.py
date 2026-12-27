import re,json
s=open('scratch/r1.svg').read()
s=s.replace('id="wall-t29aa4" class="rm-s-wall" data-layer="walls"','id="wall-t29aa4" class="rm-s-wall" data-layer="walls" data-unreached="1"')
for i in('floor-74','wall-8'):
    m=re.search(r'<path id="%s"[^>]*/>'%i,s)[0]; assert '1076,1260' in m and '1024,1312' in m
    s=s.replace(m,m.replace('1076,1260','1074,1257').replace('1024,1312','1022,1309'))
L=["919,704 944,729","904,719 929,744","960,745 975,760 976,766 974,772","946,761 960,775 964,777",
"1050,1220 1071,1220","1050,1239 1072,1239 1077,1235 1081,1231",
"1085,1255 1061,1279","1102,1268 1076,1294","1043,1297 1028,1312 1026,1317 1028,1323","1058,1312 1046,1324 1042,1326"]
x=[f'<path id="ledge-{106+i}" class="rm-s-wall_built" data-layer="walls" d="M{" L".join(p.split())}"/>' for i,p in enumerate(L)]
a=re.search(r'<path id="wall-26"[^>]*/>',s)[0]; s=s.replace(a,a+'\n'+'\n'.join(x))
open('out/drawing.svg','w').write(s)
ids=[f'ledge-{106+i}' for i in range(len(L))]
json.dump([{"id":"F009","reply":"fixed","text":"wall-t29aa4 is marked as unreached. Its floor and the way on stay. The rock between is 15 to 21 yalms high from side to side on the height map.","changed":["wall-t29aa4"]},
{"id":"F010","reply":"fixed","text":"Built ledges run along both long sides of each raised deck, on the raised lines of the height map: four on the north wreck, four on the south wreck, two on the middle wreck, whose west end has no raised deck. They are open at the stairs and planks. The south wreck's north-west hull line moved out by about 3 px, to where the data has it, so that the ledge stands clear inside.","changed":ids+["wall-8","floor-74"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='wreck-decks-plain': e['text']="The raised decks have ledges along their long sides only. Toward the mid deck there is none on purpose: stairs take up almost the whole width there. The middle wreck has one raised deck, at its east end; its west end is broken off. The dashed line in it is the end of the hold under its deck."
    if e['id']=='south-west-shore': e['for']=["decorator","reviewer"]; e['text']="Nobody can reach this shore, so its lines are pale, as on map 54/10, where it goes on. The rock ridge at (795,1365) stands between it and the rest of this map. The game map does not draw it here."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r1\n","round r2\n",1).replace("**Round r1.**","**Round r2.** F009 and F010, both fixed: the south-west shore has pale lines, and the raised decks of the wrecks have ledges along their long sides. The south wreck's north-west side moved out by about 3 px to fit the data.\n\n**Round r1.**",1).replace("what was done with each is in replies.json.","")
r=r.replace("The three wrecks are plain straight shapes with floor. The steps on their decks are stairs, for the decorator.","The three wrecks are plain straight shapes with floor, and ledges along the raised decks. The steps between the decks are stairs, for the decorator.")
open('out/report.md','w').write(r)

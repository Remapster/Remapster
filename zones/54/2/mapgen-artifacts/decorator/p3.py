import re,json
t=open('scratch/build.py').read()
a=t.index("(384,990),(330,976)"); b=t.index("(432,1560),(440,1640)")
t=t[:a]+"(384,988),(342,986),(326,996),(328,1040),(344,1052),(379,1043),(392,1053),(430,1053),(446,1038),(464,1052),(451,1074),(451,1106),(467,1118),(453,1131),(451,1163),(465,1182),(449,1195),(430,1186),(405,1208),(390,1233),(400,1247),(387,1265),(395,1304),(414,1309),(442,1301),(450,1340),(426,1386),(422,1428),(442,1480),"+t[b:]
t=t.replace('data-layer="decorations" data-unreached="1" d="{d(c,False)}"','data-layer="decorations" d="{d(c,False)}"')
open('scratch/build.py','w').write(t)
h=json.load(open('out/handoff.json'))
h[0]["text"]="The four coast lines beyond the data (coast.north-west, coast.north-east, coast.south-west, coast.south) close off the land where the sea would otherwise end without a line (S-04, S-05). coast.south-west follows the shore of map 54/3 from about y 990 to y 1300, traced from mg view --of 3 (F002). The rest of the coast in the north follows the zone's other maps loosely. South of about y 1500, and in the south-west below about y 1300, no data shows the shore: those lines are assumed. Known and left as it is: two cave tunnels of other maps, at about (430-500, 880-980) and (535-620, 970-1040), reach north past coast.south-west, so they lie under the sea here. Neither is on this map."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"coast.south-west and the edge of water.sea now follow the shore of 54/3, headland, cove and south point, traced from mg view --of 3. The place where the jetty of 54/3 stands in the water is sea now. Below about y 1300 the line is still assumed. Not changed: two cave tunnels of other maps, at about (430-500, 880-980) and (535-620, 970-1040), reach north past this coast; it could move north there if you want them on land.","changed":["coast.south-west","water.sea"]},
{"id":"F003","reply":"fixed","text":"data-unreached is off the four coast lines, so they have full strength. The walls of the reef nobody reaches stay pale.","changed":["coast.north-west","coast.north-east","coast.south-west","coast.south"]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Decorator, map 54/2, r0\n\nThere were no remarks and no findings.","# Decorator, map 54/2, r1\n\n- F002: fixed. The south-west coast and the sea follow the shore of map 54/3.\n- F003: fixed. The four coast lines have full strength.\n\nThere are no remarks. The whole decor:")
r=re.sub(r"- The outer coasts in the north.*\n","- The south-west coast follows map 54/3 from about y 990 to y 1300. The coasts in the north follow the zone's other maps loosely. South of about y 1500, and in the south-west below about y 1300, no data shows the shore: those lines are assumed.\n- Two cave tunnels of other maps, at about (430-500, 880-980) and (535-620, 970-1040), reach north past the south-west coast into the sea of this map.\n",r)
open('out/report.md','w').write(r)

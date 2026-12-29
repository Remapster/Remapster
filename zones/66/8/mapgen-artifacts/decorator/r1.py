import re,json
s=open('out/decor.svg').read()
s=re.sub(r'<circle id="clay-jar"[^>]*/>\n','',s)
s=s.replace('class="rm-f-paper rm-s-building" cx="1155.5" cy="818" r="3.5"','class="rm-f-paper rm-s-decoration" cx="1155.5" cy="818" r="4"')
X,Y=896,910
s=re.sub(r'<use id="drop-west"[^>]*/>',f'<use id="drop-west" data-layer="decorations" href="#rm-one-way" x="{X-28.6:g}" y="{Y-13.65:g}" width="72.8" height="26" transform="rotate(-87 {X} {Y})"/>',s)
for i,(g,x,y) in enumerate([('west-hall',868,1051),('east-hall',1182,1054),('south-hall',1024,1184)],1):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+f'<use id="tree-{i}" data-layer="decorations" href="#rm-conifer" x="{x-14.4:g}" y="{y-48.6:g}" width="28.8" height="50.4"/>\n',s)
open('out/decor.svg','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('trees-left-out','jars-drawn','one-way-crossings')]
h+=[{"id":"one-way-crossings","for":["reviewer"],"text":"The two red arrows mark the banks of about 3.6 yalm that run right across the way (ledge-30, ledge-31). They stand about 10 to 13 px south of the usual spot on the edge, so that the head lies in the wider part of the low chamber. Each still crosses its edge.","applies_to":{"box":[860,860,1190,935]}},
{"id":"trees-of-the-middle-hall","for":["reviewer"],"text":"Three conifers are drawn, at the trunks in the west, east and south halls. Four more trunks, at (977, 996), (1057, 990), (1016, 1064) and (1166, 996), have no stencil: it would lie over walls, corner steps or the mound, and the nearest clear spots are 17 to 26 px away.","applies_to":{"box":[950,940,1180,1070]}},
{"id":"barred-jar","for":["reviewer"],"text":"The game map does not show the barred jar with the door _jup. It is drawn as a small landmark, as on 66/2 and 66/7.","applies_to":{"box":[1150,812,1162,824]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"drop-west stands 3 px farther south and is turned 3 degrees clockwise. Head and tail are clear of the walls, and it still crosses ledge-30 from south to north.","changed":["drop-west"]},
{"id":"F005","reply":"fixed","text":"jar-cell has rm-s-decoration and r 4.","changed":["jar-cell"]},
{"id":"F006","reply":"fixed","text":"clay-jar is taken out.","changed":["clay-jar"]},
{"id":"F007","reply":"partly","text":"All seven were checked in 3D: each is a conifer on the floor of its hall. Three are drawn, at 90 % size: (868, 1051), (1182, 1054) and (1022, 1182), the last moved to (1024, 1184) to clear the tunnel mouth. The other four are not drawn, as the stencil would cover lines at its true place. The nearest spots clear of all lines at 90 % size are far off: (977, 996) would go to (987, 1010), 17 px; (1057, 990) to (1057, 1009), 19 px; (1166, 996) to (1178, 1010), 18 px; (1016, 1064) to (993, 1076), 26 px. That is 11 to 16 yalm from the trunk, against M-03. If likeness to 66/9 counts for more, those are the spots to use.","changed":["tree-1","tree-2","tree-3"]}],open('out/replies.json','w'),indent=1)

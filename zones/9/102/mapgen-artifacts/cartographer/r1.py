import json
p='out/drawing.svg'; s=open(p).read()
W=[(985,1296),(987,1291),(992,1291),(995,1288),(995,1283),(993,1280),(996,1278)]
fx=lambda q:[(2048-x,y) for x,y in q]
fy=lambda q:[(x,2612-y) for x,y in q]
S=[(1017,1345),(1019,1341),(1022,1339),(1026,1339),(1029,1341),(1031,1345)]
# floor order: west side going down, along the south, up the east side
ring=[(1011,1268),(1004,1271)]+W[::-1]+[(984,1306)]+fy(W)+[(1004,1341)]+S+[(1044,1341)]+fx(fy(W))[::-1]+[(1064,1306)]+fx(W)+[(1044,1271),(1037,1268)]
t=lambda q:' L'.join(f'{x},{y}' for x,y in q)
a=s.index('L1011,1268 L1004,1271'); e=s.index('L1037,1268 L1037,1080',a)+len('L1037,1268')
s=s[:a]+'L'+t(ring)+s[e:]
s=s.replace('L1139,883 Z"','L1139,883 Z M1014,1306 L1034,1306 L1031,1313 L1024,1316 L1017,1313 Z"',1)
a=s.index('<path id="wall-tefab0"'); e=s.index('/>',a)+2
s=s[:a]+f'<path id="wall-tefab0" class="rm-s-wall_built" data-layer="walls" d="M{t(ring[::-1])}"/>\n<path id="wall-tb55d7" class="rm-s-wall_built" data-layer="walls" d="M1014,1306 L1034,1306 L1031,1313 L1024,1316 L1017,1313 Z"/>'+s[e:]
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='shrine': x['text']="South room: a domed shrine with a crystal in a niche on its north side, about x 1006 to 1042, y 1289 to 1306. People walk round it. Plain floor lies under it for the landmark (F-02). The data has only its north half; its straight side lies on y 1306. South of that is a half-round opening in the floor, to y 1316, with nothing below in the whole zone. It has an outline and no fill, and no mark as a hole or pit, until an editor has answered (W-12, F001). The fan inside the dome looks like winding steps, at -46.8, 2 yalm over the room's floor. Editor: what does one see there in the game: the south half of the shrine, a dark opening, or a stair?"
    if x['id']=='half-pillars': x['text']="The half-round pillars along the walls of the corridors and the square room, about 1 yalm deep, are left out on purpose (W-07). The five in the south room are 2 to 2.5 yalm deep and are drawn (F002)."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
json.dump([
{"id":"F001","reply":"fixed","text":"The half-round is out of floor-1 and has one closed built wall line, wall-tb55d7, with its straight side on y 1306. It has neither data-hole nor data-pit. The handoff shrine keeps the question to the editor and now names the fan that looks like winding steps. The floor under the shrine stays.","changed":["floor-1","wall-tb55d7"]},
{"id":"F002","reply":"fixed","text":"You are right: the height map has their faces 2 to 2.5 yalm out from the wall. wall-tefab0 and the edge of floor-1 now bend round all five in a few straight pieces. The pillars of the corridors and the square room stay out, and the handoff half-pillars says so.","changed":["wall-tefab0","floor-1"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
r=r.replace("map 9/102, r0\n\nThere were no remarks or findings, and there is","map 9/102, r1\n\n## This round\n- F001, fixed: the opening south of the shrine is out of the floor and has an outline without a fill, until an editor says what one sees there.\n- F002, fixed: the south room's wall bends round its five large half-round pillars.\n- Nothing else in the drawing changed.\n\nThere are no remarks, and there is")
r=r.replace("- Half-round pillars along the walls, the","- Half-round pillars along the walls of the corridors and the square room, the")
r=r.replace("- The outline round the shrine and the gap in the floor behind it. The","- The outline round the shrine itself. The")
r=r.replace("its missing south half.","its missing south half. The fan inside the dome looks like winding steps, so a stair is possible too.")
open(p,'w').write(r)

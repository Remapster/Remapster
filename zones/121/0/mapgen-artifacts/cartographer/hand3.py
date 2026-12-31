import json
P='out/handoff.json'; h=json.load(open(P)); h=[e for e in h if e['id']!='north-arm-ledges']; D={e['id']:e for e in h}
e=D['small-pools']; e['for']=['decorator','reviewer']
e['text']=("F016: the three small pools in narrow ways are water now, from wall to wall, and floor-1 has no floor there: F-8 (714, 975) between wall-11 and wall-12, G-9 (882, 1163) between wall-13 and wall-14, H-11 (1007, 1355) between wall-15 and wall-16. "
"Decorator: please fill each with rm-f-pond (S-03), from shore to shore and wall to wall, with no edge of its own. The pale lines across the way are the shores (data-landing, S-04): people walk through, so the ways are open. In H-11 tree-15 stays where it is and may cover a part of the pool. This takes back the older handoffs that suggested no water there.")
h.insert(h.index(e)+1,{"applies_to":{"box":[714,570,820,782]},"for":["decorator","reviewer"],"id":"north-arm-shelves",
"text":"F017: ledge-1 and ledge-2 are gone. The narrow shelves along both sides of the arm to Ro'Maeve, about 2 to 3 yalms over the low ground, have no line of their own (W-05), and their floor runs out to the outer walls. This replaces north-arm-ledges."})
json.dump(h,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
json.dump([
{"id":"F016","reply":"fixed","text":"The three pools are cut out of floor-1 from wall to wall, and each has its two shores across the way as rm-s-water_edge with data-landing. The walls have a point where each shore meets them, which moves none by more than half a px. In F-8 the pool is up to 18 px wide, as the drawn way has a nook there; the water in the data is about 7 px wide. The handoff small-pools asks the decorator for rm-f-pond with no edge of its own.","changed":["floor-1","wall-11","wall-12","wall-13","wall-14","wall-15","wall-16","wall-tce387","wall-t324a6","wall-tb57c5","wall-tb81f0","wall-te834e","wall-t0d922"]},
{"id":"F017","reply":"fixed","text":"ledge-1 and ledge-2 are out, and the floor runs to the outer walls as before. My height lines across the arm show shelves about 4 to 9 px wide where I measured, mostly about 2 yalms over the low ground and up to about 3 in places, so a little higher than W-05 names; they are narrow steep banks at the foot of the wall, and the game map draws only the outer line. ledge-3 stays.","changed":["ledge-1","ledge-2"]}
],open('out/replies.json','w'),indent=2)

import json
p='out/handoff.json'; h={x['id']:x for x in json.load(open(p))}
h['backdrop']['text']=h['backdrop']['text'].replace('D-5, I-14','C-5 to F-6, I-13')
h['removed-islands']['text']=h['removed-islands']['text'].replace('over E-12 to E-13','over D-13 to F-12')
h['basin']['text']="The basin at F-9 to G-9 holds water (the plants on it are water plants), with a stone fountain in the middle at (208, 284) that rises from the basin's floor. In the game a floating rock island hangs in the basin round the fountain; it is removed, as it hid the water and part of the rim people walk on. The rim is a low step of about 0.7 yalm, and the wall preview traces only its four corner posts: take its outline from the picture."
h['line-gaps']={"id":"line-gaps","for":["cartographer"],"text":"The wall preview has no line, or only pieces, along these real edges of the floor: the slanted edge (235, 256) to (228, 264), the edge (253, 272) to (244, 282), and the broken edge without a parapet at G-10, (204, 322) to (218, 336). The floor ends at each over the void, and the picture shows it clearly."}
json.dump(list(h.values()),open(p,'w'),indent=1)

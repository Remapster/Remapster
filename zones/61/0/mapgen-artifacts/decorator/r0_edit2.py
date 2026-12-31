import json
L=json.load(open('out/labels.json'))
for x in L['labels']:
    if x['id'].endswith('z1pa'): x['label']['offset']=[-14,-198]
    if x['id'].endswith('z1p8'):
        x['anchor']['map']=[806,1227]; x['label']['offset']=[20,55]; x['arrow'].update(angle=70.0,length=38.8)
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
H=[h for h in json.load(open('out/handoff.json')) if h['id']!='way-without-name']
H+=[{"id":"vozold-slope-ends","for":["reviewer"],"applies_to":{"box":[400,888,452,960]},"text":"The west slope of the mountain Vozold ends at (443, 902), above the covered way, as remark covered-way-arrow-c7 asks. The game map draws it on down to about (402, 956); that part is left out."},
{"id":"z1pa-name-far","for":["reviewer"],"applies_to":{"box":[720,488,880,746]},"text":"The name of exit z1pa, Halvung with Map #2, stands about 190 px north of the exit, with a long arrow. Nearer, name and number together do not fit: the foot of the volcano ends at y 641 and the grid line is at y 704, and the coast is close in the west."},
{"id":"entrance-signs","for":["reviewer"],"applies_to":{"box":[480,488,1900,1344]},"text":"Halvung has nine exits here, so E-12 asks for signs made by mapgen. The preview still draws names, numbers and arrows, and the ticket asks to place those, so I placed them."}]
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)

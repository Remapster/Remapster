import json
L=json.load(open('out/labels.json'))
L['labels'].append({'id':'door.aht-urhgan-whitegate','type':'door','anchor':{'map':[1444,739]},
 'label':{'text':'Aht Urhgan\nWhitegate','align':'center','valign':'middle','offset':[-64,-67]},
 'note':'brief: exits, Aht Urhgan Whitegate (50) at (1444, 739), a teleport; finding F013. North-west of the room, as the room is too small for it'})
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
